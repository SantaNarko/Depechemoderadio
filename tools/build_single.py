"""After `yarn build` in frontend/: makes Depeche-Mode-Radio.html, one file with all scripts and styles, plus the update check."""
import re, subprocess, sys, pathlib
version = sys.argv[1].lstrip('v') if len(sys.argv) > 1 else '1.0.0'
build = pathlib.Path('frontend/build')
html = (build / 'index.html').read_text(encoding='utf-8')
for href in re.findall(r'<link href="(/static/css/[^"]+\.css)" rel="stylesheet">', html):
    css = (build / href.lstrip('/')).read_text(encoding='utf-8')
    html = html.replace('<link href="%s" rel="stylesheet">' % href, '<style>' + css + '</style>')
scripts = ''
for src in re.findall(r'<script defer="defer" src="(/static/js/[^"]+\.js)"></script>', html):
    js = (build / src.lstrip('/')).read_text(encoding='utf-8').replace('</script', '<\\/script')
    html = html.replace('<script defer="defer" src="%s"></script>' % src, '')
    scripts += '<script>' + js + '</script>'
html = html.replace('</body>', scripts + '</body>')   # the app needs the page before it runs (like defer)
pathlib.Path('Depeche-Mode-Radio.html').write_text(html, encoding='utf-8')
subprocess.run([sys.executable, 'tools/inject.py', 'Depeche-Mode-Radio.html', 'Vakajank-cy/Depechemoderadio', version, 'Depeche Mode Radio', 'Depeche-Mode-Radio.html'], check=True)
