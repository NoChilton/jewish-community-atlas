import re,json,html,subprocess,collections,datetime,sys
from pathlib import Path
D=Path(__file__).resolve().parent
ROOT=D.parent
T=json.loads((D/'tokens.json').read_text())
P=T['primitive']; S=T['semantic']; C=T['components']; M=T['metrics']; R=T['routes']
source=(ROOT/(D/'source.txt').read_text().strip()).resolve()
if not source.is_relative_to(ROOT) or source.name in ('Atlas-System-Preview.html','Atlas-Design-System.html'):raise ValueError('Choose a local uncompiled atlas')
base=source.read_text()
def test(ok,msg):
 if not ok: raise ValueError(msg)
def color(k):return P['colors'][S[k]]
def luminance(c):
 a=[int(c[i:i+2],16)/255 for i in [1,3,5]]
 return sum(k*(n/12.92 if n<=.04045 else ((n+.055)/1.055)**2.4) for k,n in zip([.2126,.7152,.0722],a))
def contrast(a,b):
 x,y=sorted([luminance(color(k)) for k in [a,b]])
 return (y+.05)/(x+.05)
for k,v in P['colors'].items():test(re.fullmatch(r'#[a-fA-F0-9]{6}',v),k)
for k in S:color(k)
for k in C:color(C[k])
checks=[]
def check(a,b,n):
 ratio=contrast(a,b);test(ratio>=n,f'{a} on {b} fails contrast {ratio:.2f}');checks.append((a,b,ratio))
for bg in ['surface','hover']:
 for k in ['text','secondary','action','coercion','pair-a','pair-b']:check(k,bg,4.5)
 for k in ['boundary','focus']:check(k,bg,3)
for a,b in [('button-label','button-fill'),('selected-label','selection')]:check(C[a],C[b],4.5)
test(not set(M).intersection(S) and not set(M).intersection(C),'namespace collision')
test(M['compact']==760,'update component media queries and viewport tests together')
test(set(R)==set('m c u h l t i forced merchant'.split()),'change route schema deliberately')
for k,r in R.items():
 test(r['shape']==('ring' if k in ('l','u') else 'line' if k in ('t','h') else 'band' if k=='c' else 'arrow'),'incompatible direction or geometry '+k)
 test(r['shape'] in ['line','band','ring','arrow'] and all(v>0 for v in r['dash']),'invalid route '+k)
 for b in ['surface','water','terrain']:check(r['role'],b,3)
test(len({(r['shape'],tuple(r['dash'])) for r in R.values()})==len(R),'ambiguous grayscale routes')
test(M['control']>=44 and M['compact-control']>=36,'hit size')
def name(k):return k+'-type' if k in S or k in C or k in M else k
def size(t):
 n=[float(x) for x in t.split(',')]
 if len(n)==1:return f'{n[0]/16:g}rem'
 test(len(n)==3 and n[0]<=n[2],'type bounds')
 return f'clamp({n[0]/16:g}rem,{n[1]:g}vw,{n[2]/16:g}rem)'
def font(t,compact=False):
 test(t['family'] in P['families'] and float(t['leading'])>=1,'font error')
 return t['weight']+' '+size(t['compact' if compact else 'size'])+'/'+t['leading']+' var(--at-'+t['family']+')'
defs={'raw-'+k:v for k,v in P['colors'].items()}|P['families']|{'s'+str(n):str(n)+'px' for n in P['space']}
defs.update({k:'var(--at-raw-'+v+')' for k,v in S.items()})
defs.update({k:'var(--at-'+v+')' for k,v in C.items()})
for k,v in M.items():
 unit='ms' if k in ['quick','transition','camera'] else '' if k in ['column','measure'] else 'px'
 defs[k]=str(v)+unit
defs['reading']=str(M['measure'])+'ch'
compact={};classes=''
for k,t in T['type'].items():
 test(min(float(t[f].split(',')[0]) for f in ('size','compact'))>=11,'type below floor')
 if k in ['prose','summary','row','action','caption']:test(float(t['compact'])>=14,k)
 defs[name(k)]=font(t);compact[name(k)]=font(t,True)
 defs[k+'-tracking']=t['tracking']+'em'
 classes+=f'.at .at-{k}{{font:var(--at-{name(k)});letter-spacing:var(--at-{k}-tracking)}}\n'
def block(o):return ':root{\n'+''.join(f' --at-{k}:{v};\n' for k,v in o.items())+'}\n'
css=block(defs)+f'@media(max-width:{M["compact"]}px){{'+block(compact)+'}\n'+classes+(D/'components.css').read_text()+(D/'bridge.css').read_text()
test(not set(re.findall(r'var\(--at-([\w-]+)',css+(D/'guide.css').read_text()))-defs.keys(),'unknown CSS token')
js='const AtlasTokens='+json.dumps(T,ensure_ascii=False,separators=(',',':'))+';\n'+(D/'graphics.js').read_text()
def checked(source):subprocess.run(['node','--check'],input=source.encode(),check=True)
checked(js)
subprocess.run(['node'],input=(js+'\n'+(D/'test.cjs').read_text()).encode(),check=True)
def inventory(s):
 css=''.join(re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))
 code=s.split('<script>')[-1]
 return collections.Counter(['paint '+x.lower() for x in re.findall(r'#[a-fA-F0-9]{3,8}\b',css+code)]+['type '+x for x in re.findall(r'(?<![\w-])font(?:-size|-family)?\s*:\s*([^;}]+)',css)]+['canvas '+x.strip() for x in re.findall(r'\.font\s*=([^;\n]{1,125})',code)])
inv=inventory(base)
baseline=D/'legacy.json'
if '--init' in sys.argv and not baseline.exists():baseline.write_text(json.dumps(inv,indent=2,sort_keys=True))
legacy=json.loads(baseline.read_text())
exceptions=json.loads((D/'exceptions.json').read_text())
for e in exceptions:
 test(all(e.get(k) for k in ('owner','reason','view','until','literal')) and datetime.date.fromisoformat(e['until'])>=datetime.date.today(),'expired/incomplete exception')
delta=inv-collections.Counter(legacy)
test(not set(delta)-{e['literal'] for e in exceptions},'unregistered legacy addition '+str(delta))
for f in ['components.css','bridge.css','graphics.js']:
 v=(D/f).read_text()
 test(not re.search(r'#[\da-fA-F]{3,8}\b|(?:rgba?|hsla?)\(|(?:font|font-size):[^;{}]*\dpx',v),'new literal in '+f)
for f,v in [('atlas.css',css),('atlas.js',js)]: (D/f).write_text(v)
# Keep route descriptions and data intact. Connect the preview only.
preview=base.replace('</style><body>','</style><style>'+css+'</style><body>').replace('<script>','<script>\n'+js+'\n',1)
def replace(a,b):
 global preview
 test(a in preview,'integration hook missing '+a[:70])
 preview=preview.replace(a,b)
replace('const routes16={','const legacyRoutes16={')
replace('const originNames=','''const routes16=Object.fromEntries(Object.keys(legacyRoutes16).map(k=>{const r=AtlasGraphics.route(k);return [k,[r.name,r.color,r.dash.join(' '),r.meaning]]}))
const originNames=''')
replace("const pair16=['#324e96','#71396d']","const pair16=['pair-a','pair-b'].map(AtlasGraphics.color)")
replace("g.fillStyle='#e1ecee'","g.fillStyle=AtlasGraphics.color('water')")
replace("g.fillStyle='#efece0'","g.fillStyle=AtlasGraphics.color('terrain')")
replace("g.font='bold 14px system-ui'","g.font=AtlasGraphics.font('place')")
replace("g.font='italic 14px Georgia'","g.font=AtlasGraphics.font('polity')")
replace("if(p.kind==='f')g.setLineDash([8,5]);if(p.kind==='u')g.setLineDash([4,6]);if('cl'.includes(p.kind))g.setLineDash([1,5])","if('fucl'.includes(p.kind))g.setLineDash(AtlasGraphics.route(({f:'forced',u:'i',c:'t',l:'t'})[p.kind]).dash)")
replace("g.font='650 '+(big?15:13)+'px system-ui'","g.font=AtlasGraphics.font('place',!big,big?15:13)")
replace("g.font='600 13px system-ui'","g.font=AtlasGraphics.font('place',true)")
replace('const x30=t=>100*(tickYear(t)-lo)/(hi-lo)','const scale30=AtlasGraphics.domain(Math.min(...list.map(o=>o.a)),Math.max(...list.map(o=>o.b))),x30=t=>100*scale30(t)')
replace('if(force)ctx.setLineDash([6,4])',"if(force)ctx.setLineDash(AtlasGraphics.route('forced').dash)")
replace('ctx.lineWidth=2.6\n if(force)','ctx.lineWidth=AtlasTokens.metrics.route\n if(force)')
replace('if(!force){ctx.globalAlpha=.2;ctx.lineWidth=11;', 'if(!force){ctx.globalAlpha=.2;ctx.lineWidth=AtlasTokens.metrics.band;')

replace('<b>Atlas studies</b>','<b>System '+T['version']+'</b>')
checked(preview.split('<script>')[-1].split('</script>')[0])
for sep,end in [('const D= ',', {loc,chapters'),('<script id=geo','</script>')]:
 test(base.split(sep)[1].split(end)[0]==preview.split(sep)[1].split(end)[0],'source data changed')
(ROOT/'Atlas-System-Preview.html').write_text(preview)
exec((D/'guide.py').read_text())
print(len(checks),'contrast checks,',len(R),'route roles,',len(T['type']),'type roles,',len(inv),'legacy entries. Integration and guide compiled.')
