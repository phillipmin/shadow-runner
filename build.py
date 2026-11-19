"""Usage: python3 build.py <version> [source.html]
Stamps the version into the app, writes app.html (claude.ai link build),
and saves a frozen copy to versions/v<version>/."""
import re, sys, os, shutil
ver = sys.argv[1]
src = sys.argv[2] if len(sys.argv) > 2 else 'index.html'
s = open(src).read()
s = re.sub(r'<small class="ver">v[\d.]+</small>', f'<small class="ver">v{ver}</small>', s)
out = f'versions/v{ver}'
os.makedirs(out, exist_ok=True)
open(os.path.join(out, 'index.html'), 'w').write(s)
# link build: the publisher adds its own <html>/<head>/<body> wrapper
_, rest = s.split('<title>', 1)
_, rest = rest.split('</title>', 1)
rest = rest.replace('</head>\n<body>\n', '', 1).replace('</body>\n</html>\n', '')
app = '<title>Shadow Runner</title>\n<meta name="claude:viewport-fit-sides" content="cover">' + rest
open(os.path.join(out, 'app.html'), 'w').write(app)
if src == 'index.html':
    open('index.html', 'w').write(s)
    shutil.copy(os.path.join(out, 'app.html'), 'app.html')
print('built', out)
