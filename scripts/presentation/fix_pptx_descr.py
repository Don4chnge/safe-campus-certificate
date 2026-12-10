"""Replace image file paths in the deck's picture descriptions with short names. Run after build_deck.js."""
import re, shutil, sys, zipfile
src = sys.argv[1] if len(sys.argv) > 1 else 'Safe_Campus_Final_Presentation.pptx'
zi = zipfile.ZipFile(src); zo = zipfile.ZipFile(src + '.tmp', 'w', zipfile.ZIP_DEFLATED)
for it in zi.infolist():
    d = zi.read(it.filename)
    if it.filename.endswith(('.xml', '.rels')):
        d = re.sub(r'descr="[^"]*/([^"/]+?)\.png"', lambda m: 'descr="' + m.group(1).split('_')[0] + '"', d.decode('utf8')).encode('utf8')
    zo.writestr(it, d)
zo.close(); zi.close(); shutil.move(src + '.tmp', src)
