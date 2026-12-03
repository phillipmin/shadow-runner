#!/usr/bin/env python3
"""음성 팩 만들기 — 코치 대사를 자연스러운 음성 파일로 미리 만든다.

index.html의 PACKS(말투별 대사·숫자 문구·목소리)를 읽어, 말투×성별마다
voices/<말투>-<f|m>.mp3 (모든 조각을 이어 붙인 파일)와 .json (조각별 시작·길이)을 만든다.

  python3 voice/gen.py                 # 전부
  python3 voice/gen.py busan-m en-f    # 일부만
  python3 voice/gen.py --script busan-m  # 녹음 대본(voice/recordings/busan-m/SCRIPT.md)만 만들기

목소리: Google Cloud Text-to-Speech (Chirp 3 HD). API 키는 환경변수 GOOGLE_TTS_KEY
(Claude 클라우드 환경에서는 네트워크 시크릿으로 자동 주입).
팀원 녹음: voice/recordings/<말투>-<f|m>/<키>.(wav|m4a|mp3|aac|ogg|webm) 파일이 있으면 AI 음성 대신 사용.
필요: Python 3, ffmpeg.  합성 결과는 voice/.cache/에 저장돼 다시 만들 때 재사용된다.
"""
import base64, hashlib, json, os, re, subprocess, sys, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 24000
GAP_B = [5,10,15,20,25,30,40,50,60,70,80,90,100,120,150,200,250,300]
PACE_B = list(range(180, 481, 10))
KMS = range(1, 22)
AUDIO_EXT = ('.wav', '.m4a', '.mp3', '.aac', '.ogg', '.webm', '.caf')

def packs():
    html = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    m = re.search(r'const PACKS=(\{.*?\});\n', html, re.S)
    return json.loads(m.group(1))

def fnv(t):  # index.html의 fnv()와 같은 계산
    h = 0x811c9dc5
    for b in t.encode('utf-8'):
        h = ((h ^ b) * 0x01000193) & 0xffffffff
    return 't%08x' % h

def tail(line):  # index.html의 tailOf()와 같은 계산
    line = re.sub(r'^\{(gap|pace)\}\s*', '', line)
    return re.sub(r'^[!?.,…\s]+', '', line).strip()

def pace_text(p, en):
    m, s = divmod(p, 60)
    if en: return f'{m} {s:02d}' if s else f'{m} flat'
    return f'{m}분' + (f' {s}초' if s else '')

def clips_for(P):
    """키 → 읽을 문장 (앱이 요청하는 모든 조각)."""
    en = P['lang'] == 'en-US'; out = {}
    for ev, lines in P['lines'].items():
        for l in lines:
            t = tail(l)
            if t: out[fnv(t)] = t
    for n in GAP_B: out[f'gap{n}'] = P['num']['gap'].replace('{n}', str(n))
    for n in KMS: out[f'km{n}'] = P['num']['km'].replace('{n}', str(n))
    for p in PACE_B:
        out[f'split{p}'] = P['num']['split'].replace('{p}', pace_text(p, en))
        out[f'pace{p}'] = P['num']['pace'].replace('{p}', pace_text(p, en))
    return out

def synth(text, lang, voice, rate):
    cache = os.path.join(ROOT, 'voice', '.cache', f'{lang}-{voice}-{rate}')
    os.makedirs(cache, exist_ok=True)
    f = os.path.join(cache, hashlib.sha1(text.encode()).hexdigest()[:16] + '.pcm')
    if os.path.exists(f): return open(f, 'rb').read()
    body = {"input": {"text": text}, "voice": {"languageCode": lang, "name": f"{lang}-Chirp3-HD-{voice}"},
            "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": SR, "speakingRate": rate}}
    req = urllib.request.Request("https://texttospeech.googleapis.com/v1/text:synthesize", data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "X-Goog-Api-Key": os.environ.get('GOOGLE_TTS_KEY', 'injected-by-environment')})
    import time
    for attempt in range(10):  # 분당 요청 한도(429)에 걸리면 점점 길게 기다렸다 다시 시도
        try:
            wav = base64.b64decode(json.load(urllib.request.urlopen(req, timeout=60))['audioContent']); break
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 503) and attempt < 9: time.sleep(min(60, 5 * 2 ** attempt)); continue
            raise SystemExit(f'Google TTS 오류 {e.code}: {e.read()[:300]!r}')
    pcm = wav[44:]  # WAV 헤더 제거 (16bit mono)
    open(f, 'wb').write(pcm); return pcm

def gemini(text, voice, style):
    """Gemini 음성(Google AI Studio): 억양 지시문과 함께 문장을 읽게 한다. 무료 한도가 작아 천천히, 결과는 캐시."""
    import time
    cache = os.path.join(ROOT, 'voice', '.cache', f'gemini-{voice}-{hashlib.sha1(style.encode()).hexdigest()[:8]}')
    os.makedirs(cache, exist_ok=True)
    f = os.path.join(cache, hashlib.sha1(text.encode()).hexdigest()[:16] + '.pcm')
    if os.path.exists(f): return open(f, 'rb').read()
    body = {"contents": [{"parts": [{"text": style + text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    req = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent",
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get('GEMINI_API_KEY', 'injected-by-environment')})
    for attempt in range(12):
        try:
            r = json.load(urllib.request.urlopen(req, timeout=120)); break
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors='ignore')
            if e.code == 429 and ('PerDay' in msg or 'per day' in msg.lower()):
                raise SystemExit('Gemini 무료 한도(하루)를 다 썼어요. 내일 같은 명령을 다시 실행하면 이어서 만들어요.')
            if e.code in (429, 500, 503) and attempt < 11:
                m = re.search(r'"retryDelay":\s*"(\d+)', msg); time.sleep(int(m.group(1)) + 2 if m else 25); continue
            raise SystemExit(f'Gemini 오류 {e.code}: {msg[:300]}')
    pcm = base64.b64decode(r['candidates'][0]['content']['parts'][0]['inlineData']['data'])
    open(f, 'wb').write(pcm); time.sleep(1); return pcm

def decode_file(path):  # 팀원 녹음 → 24kHz mono 16bit
    return subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout

def trim(pcm, thr=350, pad=0.04):
    import array
    a = array.array('h', pcm); n = len(a)
    s = next((i for i in range(n) if abs(a[i]) > thr), 0); e = next((i for i in range(n - 1, -1, -1) if abs(a[i]) > thr), n - 1)
    p = int(SR * pad); return a[max(0, s - p):min(n, e + p)].tobytes()

def build(pid, g, P):
    vid = f'{pid}-{g}'; clips = clips_for(P); rec_dir = os.path.join(ROOT, 'voice', 'recordings', vid)
    recs = {os.path.splitext(f)[0]: os.path.join(rec_dir, f) for f in (os.listdir(rec_dir) if os.path.isdir(rec_dir) else []) if f.lower().endswith(AUDIO_EXT)}
    voice, rate = P['voices'][g], P.get('gspeed', 1.0)
    use_gem = P.get('textEngine') == 'gemini'
    def get(k):
        if k in recs: return trim(decode_file(recs[k]), thr=500), 'rec'
        if use_gem and k.startswith('t'): return trim(gemini(clips[k], voice, P['style'][g])), 'gemini'
        return trim(synth(clips[k], P['lang'], voice, rate)), 'tts'
    if use_gem:  # 문장(Gemini)은 하나씩 천천히, 숫자(Chirp)는 병렬
        res = {k: get(k) for k in clips if k.startswith('t')}
        with ThreadPoolExecutor(2) as ex: res.update(zip([k for k in clips if not k.startswith('t')], ex.map(get, [k for k in clips if not k.startswith('t')])))
        res = {k: res[k] for k in clips}
    else:
        with ThreadPoolExecutor(2) as ex: res = dict(zip(clips, ex.map(get, clips)))
    gap = b'\x00\x00' * int(SR * 0.12); body = bytearray(gap); meta = {}
    for k in clips:
        pcm, _ = res[k]; start = len(body) // 2 / SR; body += pcm; meta[k] = [round(start, 3), round(len(pcm) // 2 / SR, 3)]; body += gap
    os.makedirs(os.path.join(ROOT, 'voices'), exist_ok=True)
    mp3 = os.path.join(ROOT, 'voices', vid + '.mp3')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '48k', mp3], input=bytes(body), check=True)
    used = sum(1 for v in res.values() if v[1] == 'rec'); gem = sum(1 for v in res.values() if v[1] == 'gemini')
    json.dump({'v': 1, 'voice': f"{P['lang']}-Chirp3-HD-{voice}", 'recorded': used, 'gemini': gem, 'clips': meta},
              open(os.path.join(ROOT, 'voices', vid + '.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print(f'{vid}: 조각 {len(clips)}개 (팀원 녹음 {used}개, 사투리 억양 {gem}개), {len(body)/2/SR:.0f}초, {os.path.getsize(mp3)//1024}KB')

def script(pid, g, P):
    vid = f'{pid}-{g}'; d = os.path.join(ROOT, 'voice', 'recordings', vid); os.makedirs(d, exist_ok=True)
    rows = [f'| `{k}` | {t} |' for k, t in clips_for(P).items()]
    open(os.path.join(d, 'SCRIPT.md'), 'w').write(
        f"# 녹음 대본 — {P['label']} ({'남성' if g=='m' else '여성'})\n\n"
        "한 줄 = 파일 하나. 파일 이름은 **키** 그대로(예: `gap50.m4a`, `t1a2b3c4d.m4a`), 이 폴더에 넣어주세요.\n"
        "- 휴대폰 음성 메모로 녹음해도 됩니다 (m4a·wav·mp3 모두 가능). 조용한 곳에서, 입과 휴대폰 사이 한 뼘.\n"
        "- 앞뒤 무음은 자동으로 잘라요. 신나게, 옆에서 같이 뛰는 친구처럼!\n"
        "- 숫자 조각(gap·km·split·pace)까지 녹음해야 한 문장이 한 목소리로 이어집니다. 빠진 조각은 AI 음성으로 채워요.\n"
        "- 다 넣고 `python3 voice/gen.py " + vid + "` 실행 (또는 Claude에게 '녹음 반영해서 음성 팩 다시 만들어줘').\n\n"
        f"총 {len(rows)}개\n\n| 키 (파일 이름) | 읽을 문장 |\n|---|---|\n" + '\n'.join(rows) + '\n')
    print('대본:', os.path.relpath(os.path.join(d, 'SCRIPT.md'), ROOT))

if __name__ == '__main__':
    args = sys.argv[1:]; mk_script = '--script' in args; args = [a for a in args if a != '--script']
    allp = packs(); targets = args or [f'{k}-{g}' for k, P in allp.items() for g in P['voices']]
    for t in targets:
        pid, g = t.rsplit('-', 1); (script if mk_script else build)(pid, g, allp[pid])
