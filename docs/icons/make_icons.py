"""앱 아이콘 만들기: icons/src/runners-original.jpg (흑백 달리는 두 사람) → 주황 배경 + 흰 실루엣.
실행: python3 icons/make_icons.py  (웹 아이콘, 안드로이드 앱 아이콘, QR 카드 가운데 로고를 모두 갱신)"""
from PIL import Image, ImageDraw
import numpy as np
src = Image.open('icons/src/runners-original.jpg').convert('L')
pad = Image.new('L', (src.width + 200, src.height), 255); pad.paste(src, (0, 0))
H = 1024
crop = pad.crop((95, 165, 95 + 560, 165 + 560)).resize((H, H), Image.LANCZOS)
d = np.clip((1 - np.asarray(crop) / 255. - 0.03) / 0.72, 0, 1) ** 0.85
yy, xx = np.mgrid[0:H, 0:H] / H
d *= np.clip(xx / 0.22, 0, 1) ** 1.2 * np.clip((1 - yy) / 0.12, 0, 1)   # 꼬리 끝을 부드럽게 사라지게
fig = Image.fromarray(np.dstack([np.full((H, H, 3), [255, 250, 244]), d * 255]).astype('uint8'), 'RGBA')

def grad(s):
    y, x = np.mgrid[0:s, 0:s] / s; g = (x * 0.4 + y * 0.6)[..., None]
    return Image.fromarray((np.array([255, 122, 69]) * (1 - g) + np.array([232, 68, 30]) * g).astype('uint8')).convert('RGBA')

def icon(s, scale=1.0, bg=True):
    out = grad(s) if bg else Image.new('RGBA', (s, s), (0, 0, 0, 0))
    n = int(s * scale); out.alpha_composite(fig.resize((n, n), Image.LANCZOS), ((s - n) // 2,) * 2); return out

icon(1024).save('icons/icon-1024.png'); icon(512).save('icons/icon-512.png'); icon(192).save('icons/icon-192.png')
icon(180).convert('RGB').save('icons/apple-touch-icon.png')
icon(512, .78).save('icons/maskable-512.png'); icon(192, .78).save('icons/maskable-192.png')
icon(64).resize((32, 32), Image.LANCZOS).save('icons/favicon-32.png')
res = 'native/android/app/src/main/res'
for k, s in {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}.items():
    icon(s).save(f'{res}/mipmap-{k}/ic_launcher.png')
    m = Image.new('L', (s, s), 0); ImageDraw.Draw(m).ellipse((0, 0, s - 1, s - 1), fill=255)
    c = Image.new('RGBA', (s, s), (0, 0, 0, 0)); c.paste(icon(s, .86), (0, 0), m); c.save(f'{res}/mipmap-{k}/ic_launcher_round.png')
    icon(int(s * 108 / 48), .66, bg=False).save(f'{res}/mipmap-{k}/ic_launcher_foreground.png')
# QR 카드 가운데 로고 교체 (QR 무늬는 그대로, 가운데 로고 자리만)
card = Image.open('qr/shadow-runner-qr-card.png').convert('RGBA')
x0, y0, s = 690, 890, 220
ImageDraw.Draw(card).rectangle((x0 - 4, y0 - 4, x0 + s + 4, y0 + s + 4), fill=(255, 255, 255, 255))
m = Image.new('L', (s, s), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, s - 1, s - 1), radius=44, fill=255)
card.paste(icon(s), (x0, y0), m); card.convert('RGB').save('qr/shadow-runner-qr-card.png')
print('done')
