"""Usage: python3 build.py <version> [source.html]
Stamps the version into the app, makes an older-browser-compatible build
(JS lowered to Safari 11 / ES2017 syntax + small polyfills, checked with a
strict ES2017 parser), writes app.html (claude.ai link build) and saves frozen
copies to versions/v<version>/.  The root index.html stays the editable source."""
import re, sys, os, shutil, subprocess

ver = sys.argv[1]
src = sys.argv[2] if len(sys.argv) > 2 else 'index.html'
s = open(src).read()
s = re.sub(r'<small class="ver">v[\d.]+</small>', f'<small class="ver">v{ver}</small>', s)
if src == 'index.html':
    open('index.html', 'w').write(s)  # keep the source's version badge current

POLYFILLS = r"""/* 구형 브라우저용 보완 (Safari 11~15) */
(function(){function at(n){n=Math.trunc(n)||0;if(n<0)n+=this.length;return n<0||n>=this.length?undefined:this[n]}
[Array,String].forEach(function(C){if(!C.prototype.at)Object.defineProperty(C.prototype,'at',{value:at,writable:true,configurable:true})});
if(!Object.fromEntries)Object.fromEntries=function(it){var o={};Array.from(it).forEach(function(e){o[e[0]]=e[1]});return o};
var P=window.CanvasRenderingContext2D&&CanvasRenderingContext2D.prototype;
if(P&&!P.roundRect)P.roundRect=function(x,y,w,h,r){r=Math.min(typeof r==='number'?r:0,Math.abs(w)/2,Math.abs(h)/2);
  this.moveTo(x+r,y);this.arcTo(x+w,y,x+w,y+h,r);this.arcTo(x+w,y+h,x,y+h,r);this.arcTo(x,y+h,x,y,r);this.arcTo(x,y,x+w,y,r);this.closePath();return this};
})();
"""

def compat(html):
    m = re.search(r'<script>\n(.*?)</script>', html, re.S)  # the app's own inline script
    code = POLYFILLS + m.group(1)
    out = subprocess.run(['node_modules/.bin/esbuild', '--loader=js', '--target=safari11', '--log-level=error', '--charset=utf8'],
                         input=code, capture_output=True, text=True)
    if out.returncode:
        sys.exit('esbuild failed:\n' + out.stderr)
    js = out.stdout
    chk = subprocess.run(['node', '-e', "const a=require('acorn');let s='';process.stdin.on('data',d=>s+=d).on('end',()=>{a.parse(s,{ecmaVersion:2017,sourceType:'script'});console.log('ES2017 OK')})"],
                         input=js, capture_output=True, text=True)
    if chk.returncode:
        sys.exit('compat check failed (syntax newer than ES2017):\n' + chk.stderr[-800:])
    return html[:m.start(1)] + js + html[m.end(1):]

c = compat(s)
out = f'versions/v{ver}'
os.makedirs(out, exist_ok=True)
open(os.path.join(out, 'index.html'), 'w').write(c)
# link build: the publisher adds its own <html>/<head>/<body> wrapper
_, rest = c.split('<title>', 1)
_, rest = rest.split('</title>', 1)
rest = rest.replace('</head>\n<body>\n', '', 1).replace('</body>\n</html>\n', '')
app = '<title>Shadow Runner</title>\n<meta name="claude:viewport-fit-sides" content="cover">' + rest
open(os.path.join(out, 'app.html'), 'w').write(app)
if src == 'index.html':
    shutil.copy(os.path.join(out, 'app.html'), 'app.html')
    # GitHub Pages 공개 주소용 (호환 빌드)
    os.makedirs('docs', exist_ok=True)
    shutil.copy(os.path.join(out, 'index.html'), 'docs/index.html')
    open('docs/.nojekyll', 'w').close()
    # 홈 화면 설치(PWA): 앱 정보·아이콘·서비스 워커(버전마다 저장본 갱신)
    for f in ('manifest.webmanifest', 'privacy.html'):
        shutil.copy(f, os.path.join('docs', f))
    if os.path.isdir('apk'):  # 안드로이드 앱 파일 → 공개 주소 app/shadow-runner.apk
        shutil.copytree('apk', 'docs/app', dirs_exist_ok=True)
    if os.path.isdir('icons'):
        shutil.copytree('icons', 'docs/icons', dirs_exist_ok=True)
    open('docs/sw.js', 'w').write(open('sw.js').read().replace('__VERSION__', ver))
    # 고품질 음성 팩 (voice/gen.py가 만든 voices/) → 공개 주소에서도 쓰도록 복사
    if os.path.isdir('voices'):
        shutil.copytree('voices', 'docs/voices', dirs_exist_ok=True)
print('built', out, '(compatible build)')
