# 팀원 가이드 — Shadow Runner 함께 고치기

아이디어가 떠오르면 누구나 직접 앱을 고쳐서 올릴 수 있습니다. 고친 내용은 **Pull Request(PR)**로 모이고, 저장소 주인이 합치면 공개 주소에 1~2분 안에 반영됩니다.

- 앱 공개 주소: https://phillipmin.github.io/shadow-runner/
- 저장소: https://github.com/phillipmin/shadow-runner

```
내 아이디어 → Claude로 수정 → Pull Request → 주인이 Merge → 공개 주소 자동 반영 → 모두가 새 버전 확인
```

## 1단계. GitHub 계정 만들고 팀에 등록하기 (처음 한 번)
1. https://github.com/signup 에서 계정을 만듭니다.
2. 만든 **GitHub 아이디**를 단톡방에 올립니다.
3. 저장소 주인이 Collaborator로 추가하면 메일이 옵니다. 메일의 **Accept invitation**을 누르면 끝입니다.

## 2단계. 고치기 — 둘 중 편한 방법 하나

### 방법 A. 웹에서 Claude로 (설치 없음, 추천)
Claude 유료 요금제가 필요합니다.
1. https://claude.ai/connect-github 에서 내 GitHub 계정을 연결합니다. Claude GitHub App 설치 화면이 나오면 설치하고 `phillipmin/shadow-runner`를 허용합니다.
2. https://claude.ai/code 에서 저장소 `phillipmin/shadow-runner`를 골라 새 세션을 엽니다.
3. 원하는 내용을 말로 요청합니다.
   > 예) "레이스 중에 남은 거리를 음성으로 알려주는 기능을 추가하고, 작업 브랜치에 올린 뒤 Pull Request를 만들어줘"
4. Claude가 저장소의 규칙(`CLAUDE.md`)대로 고치고, 빌드하고, PR까지 만들어 줍니다. 끝나면 PR 링크를 단톡방에 공유합니다.

### 방법 B. 내 PC에서 직접 (Git · Node.js · Python 3 · Claude Code 설치)
```bash
git clone https://github.com/phillipmin/shadow-runner.git
cd shadow-runner
npm install
git checkout -b idea/내-아이디어
claude
```
Claude Code가 열리면 방법 A의 3번처럼 요청합니다. 직접 고칠 때는 `index.html`만 수정하고 `python3 build.py <버전>`으로 빌드한 뒤 PR을 엽니다.

### 코딩도 Claude도 어렵다면
저장소의 **Issues → New issue**에 아이디어를 적어주세요. 누군가 반영해 줍니다.

## 지켜주세요
- **원본은 `index.html` 하나뿐입니다.** `docs/`, `app.html`, `versions/`는 빌드가 만드는 파일이라 직접 고치지 않습니다.
- **main에 바로 올리지 않습니다.** 항상 자기 브랜치(`idea/…`) → Pull Request로 올립니다.
- **버전 번호는 합칠 때 확정합니다.** PR에서는 임시로 다음 번호를 써도 되고, 겹치면 주인이 합칠 때 정리합니다.
- **CHANGELOG.md 맨 위에** 무엇을 왜 바꿨는지 한두 줄 적습니다.
- **충돌이 나면** Claude에게 "최신 main을 받아서 충돌 해결해줘"라고 요청하세요.
- **새 버전 받기:** 작업 전에 `git pull` (방법 A는 새 세션을 열면 자동으로 최신 버전).

## 코치 음성을 바꾸거나 녹음하려면
- **대사 수정:** `index.html`의 `PACKS`에서 고칩니다. 숫자는 대사 맨 앞 `{gap}`(거리)·`{pace}`(페이스)에만 넣을 수 있어요. 고친 뒤 `python3 voice/gen.py`로 음성 팩을 다시 만듭니다 (Google TTS API 키 필요: 환경변수 `GOOGLE_TTS_KEY`. 키가 없으면 PR에 "음성 다시 만들어 주세요"라고 남겨주세요).
- **내 목소리로 녹음:** `voice/recordings/busan-m/SCRIPT.md`처럼 대본의 문장을 한 줄씩 녹음해, 파일 이름을 키 그대로(`gap50.m4a` 등) 해당 폴더에 넣고 PR을 올려주세요. 다른 말투 대본은 `python3 voice/gen.py --script <말투>-<f|m>`로 만들 수 있어요.

## 참고
- 공개 주소(GitHub Pages)에서는 실제 GPS를 쓸 수 있고, 멀티플레이는 claude.ai 링크에서만 됩니다.
- claude.ai 링크(https://claude.ai/artifact/S3pbrasKRbTjh8DFMb6uQw)는 저장소 주인만 다시 게시할 수 있습니다.
