from pathlib import Path
from html import escape
import json, base64, struct
pairs=json.loads(Path('dist/maps/pairs.json').read_text())
assert len(pairs)==8
body=''
for i,p in enumerate(pairs,1):
 title=escape(p['title'])
 body+=f'<section><h2><small>{i:02d}</small>{title}</h2><p>{escape(p["note"])}</p><div class="pair">'
 assert len(p['images'])==2 and len(set(p['images']))==2
 for version,img in enumerate(p['images'],30):
  width,height=struct.unpack('>II',base64.b64decode(img)[16:24])
  assert (width,height)==(p['w']*2,p['h']*2)
  body+=f'<figure><figcaption>V{version}</figcaption><img width="{width}" height="{height}" alt="{title}, V{version}" src="data:image/png;base64,{img}"></figure>'
 body+='</div></section>'
page="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Jewish Community Atlas — V31 map studies</title>
<style>
*{box-sizing:border-box}body{margin:auto;padding:0 4vw 5rem;max-width:1590px;background:#faf9f4;color:#163634;font:16px/1.5 system-ui,sans-serif}
header{padding:3rem 0 2rem}header div,small,figcaption,nav{font:650 13px/1.4 system-ui,sans-serif;letter-spacing:.07em;text-transform:uppercase}
header div,small{color:#855037}h1,h2{font:normal clamp(38px,5vw,78px)/1.08 Georgia,serif;letter-spacing:-.034em;margin:.35em 0}
h2{font-size:clamp(26px,2.6vw,40px)}small{margin-right:1.3em;vertical-align:middle}
p{max-width:70ch;margin:.4rem 0 1.4rem;color:#435a57}header p{font-size:18px;margin-bottom:0}
.pair,nav{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1.5vw}
nav{position:sticky;top:0;background:#faf9f4;padding:.8rem 0;border-top:2px solid;border-bottom:1px solid}
nav span:last-child{color:#086c61}section{padding:1.1rem 0 2.2rem;border-bottom:1px solid #b6bfba;break-inside:avoid}
figure{margin:0}img{display:block;width:100%;height:auto;outline:1px solid #22333320}
section:not(:first-child) img{max-width:540px}figcaption{display:none}footer{padding-top:2rem}
@media(max-width:700px){nav{display:none}.pair{grid-template-columns:1fr}figcaption{display:block;margin:.55rem 0}header{border-bottom:1px solid}}
@media print{nav{position:static}figcaption{display:block}section{padding:.5rem 0}}
</style>
<header><div>Jewish Community Atlas　 /　Cartography　 /　31</div>
<h1>Reading the routes</h1>
<p>Follow the paths out of Iberia, then compare six regional maps. Look first at the contrast between the journeys and the territories beneath them. On the smaller maps, check the space between names, symbols and distance bars.</p></header>
<nav aria-label="Comparison columns"><span>V30　 /　Baseline</span><span>V31　 /　Proposed</span></nav>
<main>"""+body+"""</main><footer><strong>How to read these studies</strong><p>Each pair uses the same date, extent and atlas data. The two Mediterranean views isolate six places and three connections. The six insets use their full place lists. Territory colors distinguish neighboring jurisdictions. Line width does not measure population.</p>
<p>These are direct canvas renders with controls omitted. The renderer uses Arial for system sans and rounds weight 650 to 700 in both columns. Browser fonts and label placement may differ. Scale bars show approximate distances at the center latitude.</p></footer></html>"""
Path('Atlas-V31-Comparison.html').write_text(page)
print('Verified eight pairs and sixteen embedded images')
