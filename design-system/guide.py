esc=html.escape
version=T['version']
def fmt(t):
 v=t.split(',')
 return v[0]+' px' if len(v)==1 else v[0]+'–'+v[-1]+' px'
def typeset(k,t):
 return f"""<div class="sample"><div><b class="at-label">{k.title()}</b><small>{fmt(t['size'])} · {t['weight']} / {t['leading']}<br>Compact {fmt(t['compact'])}<br>--at-{name(k)}</small></div><div><div class="at-{k}">{esc(t['example'])}</div><small>{esc(t['use'])}</small></div></div>"""
extras={}
extras['type']='''<div class="at-figure"><label for="word" class="at-label">Try a name or question</label><div class="at-rail"><input id="word" value="Where did Spain’s Jews go?" style="flex:1"><select id="role" aria-label="Type role">'''+''.join(f'<option>{k}</option>' for k in T['type'])+'''</select></div><div id="specimen" class="at-question" dir="auto">Where did Spain’s Jews go?</div></div>'''+''.join(typeset(k,t) for k,t in T['type'].items())
extras['script']='''<figure class="at-figure"><div class="at-quotation">Jerusalem　<bdi lang="he" dir="rtl">ירושלים</bdi>　<bdi lang="ar" dir="rtl">القدس</bdi></div><div class="at-quotation">Yiddish　<bdi lang="yi" dir="rtl">ייִדיש</bdi>　·　Judeo-Spanish　·　മലയാളം</div><figcaption>Check mark placement, baseline, direction and fallback fonts on each target device. These are type specimens.</figcaption></figure>'''
extras['color']='<div class="chips">'+''.join(f'<div><b style="background:{color(k)}"></b>{k.title()}<small>{color(k).upper()} · {contrast(k,"surface"):.2f} ∶ 1</small></div>' for k in S)+'</div><p class="at-caption">Ratios compare each solid swatch with paper. Backgrounds and quiet dividers serve different roles from reading text.</p><details><summary>All '+str(len(checks))+' tested pairs</summary><table><thead><tr><th>Mark</th><th>Ground</th><th>Ratio</th></tr></thead><tbody>'+''.join(f'<tr><td>{a}</td><td>{b}</td><td>{v:.2f}</td></tr>' for a,b,v in checks)+'</tbody></table></details>'
extras['space']='<div id="spacing">'+''.join(f'<div><i style="height:{n}px"></i><small>{n}</small></div>' for n in P['space'])+'</div>'
extras['layout']='''<figure class="at-figure"><div class="at-grid"><div class="demo at-map">Geography · 8</div><div class="demo at-aside">In focus · 4</div><div class="demo">First subject · 6</div><div class="demo">Second subject · 6</div></div><figcaption>Wide grid specimen. The reading order survives stacking at narrow widths.</figcaption></figure>'''
extras['routes']='''<div class="at-rail at-controls"><button id="gray" aria-pressed="false">Grayscale</button><button id="backing" aria-pressed="false">Water background</button></div><div class="routeGrid" id="routes">'''+''.join(f'<div><div data-key="{k}">{esc(r["name"])}</div><small>{esc(r["meaning"])}<br>{r["shape"].title()} · {(" / ".join(map(str,r["dash"]))+" px") if r["dash"] else "solid"}</small></div>' for k,r in R.items())+'</div>'
extras['figures']='''<figure class="at-figure"><h3>One year, different time spans</h3><div class="axis"><span>1391</span><span>1550</span></div>'''+''.join(f'<div class="at-row">{lbl}</div><div class="track" aria-hidden="true"><i class="{cl}" style="left:{100*(a-1391)/159:.4f}%;'+(f'width:{100*(b-a)/159:.4f}%' if a!=b else '')+'"></i></div>' for lbl,a,b,cl in [('Toledo · 1391–1497',1391,1497,''),('Expulsion order · 1492',1492,1492,'point'),('Regional movements · 1492–1550',1492,1550,''),('Approximate interval · illustrative example, c. 1440–1500',1440,1500,'approx')])+'''<figcaption>A dot records a dated event. A bar describes coverage. The outline demonstrates uncertainty with a hypothetical interval.</figcaption></figure>
<figure class="at-figure"><h3>What did the studies sample?</h3><table><thead><tr><th>Community</th><th>Local language</th><th class="at-num">Participants</th></tr></thead><tbody><tr><th scope="row">Bene Israel</th><td>Marathi</td><td class="at-num">18</td></tr><tr><th scope="row">Cochin Jews</th><td>Judeo-Malayalam</td><td class="at-num">21</td></tr></tbody></table><figcaption>Genome-wide study samples from the atlas’s Western India comparison. These counts describe participants only.</figcaption></figure>'''
extras['controls']='''<div class="at-rail"><button class="at-primary" id="step">Next period →</button><button id="pin" aria-pressed="false">Pin year</button><button disabled>Unavailable</button></div><p id="year" class="at-year at-digits" style="margin:var(--at-s16) 0" aria-live="polite">1492 CE</p><div id="feedback" role="status" class="at-caption">Try the period and pin controls.</div><details><summary>Reading the dates</summary><p>These stops demonstrate historical period navigation. The last stop returns to the first.</p></details>'''
sections=[];nav=[];dl=False
def close():
 global dl
 if dl:sections.append('</dl>');dl=False
for line in (D/'standards.txt').read_text().splitlines():
 if not line:continue
 if '|' in line:
  if not dl:sections.append('<dl>');dl=True
  a,b=line.split('|',1);sections.append(f'<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>');continue
 close()
 if line.startswith('# '):
  if nav:sections.append('</section>')
  n=len(nav)+1;title=esc(line[2:]);nav.append(f'<a href="#s{n}"><span>{n:02}</span>{title}</a>')
  sections.append(f'<section id="s{n}"><div class="at-kicker">CHAPTER {n:02}</div><h2 class="at-section">{title}</h2>')
 elif line.startswith('## '):sections.append('<h3 class="at-subhead">'+esc(line[3:])+'</h3>')
 elif line.startswith('@'):sections.append(extras[line[1:]])
 else:sections.append('<p class="at-lead">'+esc(line)+'</p>')
close();sections.append('</section>')
logic="""
const by=id=>document.getElementById(id)
document.querySelectorAll('[data-key]').forEach(e=>e.innerHTML=AtlasGraphics.key(e.dataset.key))
by('word').oninput=()=>by('specimen').textContent=by('word').value
by('role').onchange=()=>by('specimen').className='at-'+by('role').value
function toggle(id,cb){const e=by(id);e.onclick=()=>{const state=e.getAttribute('aria-pressed')!=='true';e.setAttribute('aria-pressed',state);cb(state)}}
toggle('gray',v=>by('routes').style.filter=v?'grayscale(1)':'none')
toggle('backing',v=>by('routes').style.background=v?'var(--at-map-background)':'')
let yearIndex=1,dates=[1460,1492,1550],pinned=null
function feedback(){by('feedback').textContent=pinned?'Pinned year · '+pinned+' CE':'No pinned year.';by('pin').textContent=pinned?'Unpin year':'Pin year'}
toggle('pin',v=>{pinned=v?dates[yearIndex]:null;feedback()})
by('step').onclick=()=>{yearIndex=(yearIndex+1)%dates.length;by('year').textContent=dates[yearIndex]+' CE';by('step').textContent=yearIndex===2?'First period ↺':'Next period →';feedback()}
"""
checked(js+logic)
guide='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Jewish Histories · Design system</title><style>'''+css+(D/'guide.css').read_text()+'''</style><body class="at"><header><div class="at-kicker">JEWISH HISTORIES　 /　 ATLAS　　 '''+version+'''</div><h1 class="at-question">A visual language for parallel histories</h1><p>Design standards for maps, historical accounts and evidence across the Jewish Diaspora Atlas.</p></header><div class="wrap"><nav aria-label="Design system chapters">'''+''.join(nav)+'</nav><main>'+''.join(sections)+'</main></div><script>'+js+logic+'</script></body></html>'
test(len(nav)==9 and len(extras)==8 and guide.count('data-key=')==9,'guide coverage')
(ROOT/'Atlas-Design-System.html').write_text(guide)
