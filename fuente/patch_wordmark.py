#!/usr/bin/env python3
"""Reemplaza la palabra 'Imperial' escrita con tipografía por las letras del logo (wordmark vectorizado del logo de imperial.cl).
- Paneles, control, MIDI, panel de muestra y portada: un script cambia cada 'Imperial' visible por el wordmark (blanco o azul según el color del texto).
  No toca imperial.cl ni #EspírituImperial.
- Stingers: el sello pasa a 'ESPÍRITU' + wordmark."""
import base64, glob, os, re, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
WMD = os.path.dirname(os.path.abspath(__file__))
B = lambda n: 'data:image/svg+xml;base64,' + base64.b64encode(open(os.path.join(WMD, n), 'rb').read()).decode()
WW, WA = B('imperial_wordmark_blanco.svg'), B('imperial_wordmark_azul.svg')
JS = r'''<script id="imp-wm">(function(){var W={w:'__WW__',a:'__WA__'};
var RX=/(^|[^#@.\/\wÀ-ÿ])(imperial)(?![\wÀ-ÿ]|\.cl)/gi,SKIP={SCRIPT:1,STYLE:1,TEXTAREA:1,OPTION:1,SELECT:1,TITLE:1,INPUT:1,NOSCRIPT:1,CODE:1};
function lum(c){var m=(c||'').match(/[\d.]+/g);if(!m)return 1;return(.2126*m[0]+.7152*m[1]+.0722*m[2])/255}
function bgOf(e){for(;e&&e.nodeType===1;e=e.parentElement){var c=getComputedStyle(e).backgroundColor,m=(c||'').match(/[\d.]+/g);if(m&&(m.length<4||+m[3]>.5))return(.2126*m[0]+.7152*m[1]+.0722*m[2])/255}return null}
function onDark(p){var b=bgOf(p);return b===null?lum(getComputedStyle(p).color)>.5:b<.5}
function proc(t){var p=t.parentNode;if(!p||SKIP[p.nodeName]||(p.closest&&p.closest('.no-wm,svg,a[href^="http"]')))return;var s=t.nodeValue;RX.lastIndex=0;if(!RX.test(s))return;RX.lastIndex=0;
 var light=onDark(p),f=document.createDocumentFragment(),last=0,m;
 while((m=RX.exec(s))){var st=m.index+m[1].length;f.appendChild(document.createTextNode(s.slice(last,st)));var im=document.createElement('img');im.className='imp-wm';im.alt='Imperial';im.src=light?W.w:W.a;im.onload=fit;f.appendChild(im);last=st+m[2].length}
 f.appendChild(document.createTextNode(s.slice(last)));p.replaceChild(f,t)}
function walk(n){if(n.nodeType===3)return proc(n);if(n.nodeType!==1||SKIP[n.nodeName])return;[].slice.call(n.childNodes).forEach(walk)}
var ft;function fit(){clearTimeout(ft);ft=setTimeout(function(){if(window.fitAll)try{fitAll()}catch(e){}},20)}
var st=document.createElement('style');st.textContent='img.imp-wm{display:inline-block;height:.72em;width:auto;max-width:none;vertical-align:baseline;margin:0 .05em;border:0;border-radius:0;box-shadow:none;background:none}';document.head.appendChild(st);
new MutationObserver(function(ms){ms.forEach(function(m){if(m.type==='characterData')proc(m.target);else[].forEach.call(m.addedNodes,walk)});fit()}).observe(document.body,{subtree:true,childList:true,characterData:true});
walk(document.body);fit();window.impWordmark=function(){walk(document.body)}})();</script>'''.replace('__WW__', WW).replace('__WA__', WA)

LOCK_OLD = '''<div style="font:900 150px/0.9 &quot;Roboto Condensed&quot;,sans-serif;color:#fff;letter-spacing:-1px;white-space:nowrap;text-align:center"><span style="display:block;font-weight:400;font-size:60px;letter-spacing:18px;margin-right:-18px;color:#C9D7EA">ESPÍRITU</span>IMPERIAL</div><img src="'+LOGO+'" style="width:'+(w||260)+'px"></div>\''''
LOCK_NEW = '''<div style="display:flex;flex-direction:column;align-items:center;white-space:nowrap"><span style="display:block;font:400 60px/1 &quot;Roboto Condensed&quot;,sans-serif;letter-spacing:18px;margin-right:-18px;color:#C9D7EA">ESPÍRITU</span><img src="__WW__" alt="Imperial" style="display:block;height:122px;width:auto;margin-top:26px"></div></div>\''''.replace('__WW__', WW)

n = 0
for f in sorted(glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True)):
    if '/.git/' in f: continue
    s = open(f, encoding='utf-8').read(); o = s
    if LOCK_OLD in s: s = s.replace(LOCK_OLD, LOCK_NEW)
    if 'Stinger' not in os.path.basename(f) and '</body>' in s:
        s = re.sub(r'<script id="imp-wm">.*?</script>', '', s, flags=re.S)
        i = s.rindex('</body>'); s = s[:i] + JS + s[i:]
    if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1; print('ok', os.path.relpath(f, ROOT))
print(n, 'archivos')
