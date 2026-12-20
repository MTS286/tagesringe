"""Macht eine index.html aus dem Claude-Projekt fit für GitHub Pages.
Aufruf: python3 tools/github-patch.py <quelle/index.html> <ziel/index.html>
Mehrfaches Anwenden schadet nicht. Der Block aus tools/extras.html wird vor </body> eingesetzt."""
import sys, os, re
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
extras = open(os.path.join(here, 'extras.html'), encoding='utf-8').read().strip()

HEAD = '''<!-- GitHub-Pages-Paket: Schrift lokal, App-Icon, Manifest -->
<link rel="stylesheet" href="fonts/lexend.css">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="32x32" href="icons/favicon-32.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#ffffff">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#0e1014">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Tagesringe">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
'''
# 1. Google Fonts raus, lokale Schrift + Icons + Manifest rein
s = re.sub(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\s*\n?', '', s)
s = re.sub(r'<link href="https://fonts\.googleapis\.com/css2\?family=Lexend[^>]*>\s*\n?', '', s)
if 'GitHub-Pages-Paket: Schrift lokal' not in s:
    s = re.sub(r'(<meta name="viewport"[^>]*>\n)', lambda m: m.group(1) + HEAD, s, count=1)

# 2. three.js zuerst lokal laden, sonst vom CDN (damit es auch in Claude weiter geht)
CDN = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js'
old = ("if(!threeP)threeP=new Promise((ok,bad)=>{const sc=document.createElement('script');sc.src='" + CDN +
       "';sc.onload=ok;sc.onerror=()=>{threeP=null;bad()};document.head.appendChild(sc)});")
new = ("if(!threeP)threeP=new Promise((ok,bad)=>{const load=(u,alt)=>{const sc=document.createElement('script');sc.src=u;sc.onload=ok;"
       "sc.onerror=()=>{sc.remove();if(alt)load(alt);else{threeP=null;bad()}};document.head.appendChild(sc)};load('vendor/three.min.js','" + CDN + "')});")
if new not in s:
    if old in s: s = s.replace(old, new)
    else: print('Hinweis: three.js-Zeile nicht gefunden, bitte von Hand prüfen.')

# 3. Sicherung / Einrichtung / Offline-Block vor </body>
s = re.sub(r'<!-- GitHub-Pages-Paket: Sicherung.*?</script>\n', '', s, flags=re.S)
i = s.rfind('</body>')
s = s[:i] + extras + '\n' + s[i:]
open(dst, 'w', encoding='utf-8').write(s)
print('fertig:', dst)
