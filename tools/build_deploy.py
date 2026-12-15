# Builds deploy/: the same app with its libraries bundled and a CSP that forbids sending data anywhere.
import shutil, os, re, sys
# usage: python3 tools/build_deploy.py <node_modules>   (reads tools/source.html, writes index.html and lib/ at the repo root)
src = os.path.dirname(os.path.abspath(__file__))
nm = sys.argv[1]  # node_modules folder with pdfjs-dist@3.11.174 and pdf-lib@1.17.1
out = os.path.dirname(src); shutil.rmtree(out + '/lib', ignore_errors=True); os.makedirs(out + '/lib')
pj = nm + '/pdfjs-dist/'
for f in ['build/pdf.min.js', 'build/pdf.worker.min.js']: shutil.copy(pj + f, out + '/lib/')
shutil.copy(nm + '/pdf-lib/dist/pdf-lib.min.js', out + '/lib/')
shutil.copytree(pj + 'cmaps', out + '/lib/cmaps'); shutil.copytree(pj + 'standard_fonts', out + '/lib/standard_fonts')
shutil.copy(pj + 'LICENSE', out + '/lib/LICENSE-pdfjs.txt'); shutil.copy(nm + '/pdf-lib/LICENSE.md', out + '/lib/LICENSE-pdf-lib.md')
h = open(src + '/source.html', encoding='utf-8').read()
def rep(a, b):
    global h
    assert h.count(a) == 1, a
    h = h.replace(a, b)
rep('https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js', 'lib/pdf.min.js')
rep('https://cdnjs.cloudflare.com/ajax/libs/pdf-lib/1.17.1/pdf-lib.min.js', 'lib/pdf-lib.min.js')
rep("'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js'", "'lib/pdf.worker.min.js'")
csp = ("default-src 'none'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
       "font-src https://fonts.gstatic.com data:; img-src 'self' data: blob:; worker-src 'self' blob:; "
       "connect-src 'self'; form-action 'none'; base-uri 'none'")
rep('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta http-equiv="Content-Security-Policy" content="%s">' % csp)
rep('<script src="lib/pdf.min.js"></script>', "<script>window.PDFJS_OPT={cMapUrl:'lib/cmaps/',cMapPacked:true,standardFontDataUrl:'lib/standard_fonts/'}</script>\n<script src=\"lib/pdf.min.js\"></script>")
open(out + '/index.html', 'w', encoding='utf-8').write(h)
print('ok')
