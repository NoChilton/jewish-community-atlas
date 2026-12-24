from pathlib import Path
s=Path('dist/index.html').read_text()
def patch(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
patch('</style><body>', '</style><style>'+Path('studies/v30/study.css').read_text()+'</style><body>')
patch('<header class=mast>', '''<div id="proof30" role="region" aria-label="Design comparison"><b>Atlas studies</b><select aria-label="Select a study" id="choose30" onchange="open30(this.value)"><option value="" disabled>Choose a study</option><option selected value="0">01　Spain, 1492</option><option value="1">02　Western India</option><option value="2">03　Ashkenaz</option></select><div><button id="old30" aria-pressed="false" onclick="switch30(false)">Original</button><button id="new30" aria-pressed="true" onclick="switch30(true)">V30</button></div></div><header class=mast>''')
patch('restore();loadPolities()',Path('studies/v30/study.js').read_text()+'\nrestore();loadPolities()')
patch('function pair(){','function pair(){\nif(modern30()&&[30,31].includes(idx)&&idx+second===61)return coast30()')
patch('function profileIntro(p){return','function profileIntro(p){if(modern30()&&idx===0)return ash30(p);return')
patch('stage=n;selected=-1;custom=false;sourceContext=false;year=autoDate()', '''stage=n;selected=-1;custom=false;sourceContext=false;year=autoDate()
 document.querySelectorAll('.row30').forEach((e,i)=>e.setAttribute('aria-pressed',i===n))''')
patch('function parallelAt(t,reset=false,push=true){','function parallelAt(t,reset=false,push=true){\n $("choose30").value=t===1492?"0":"" ')
patch('function startPage(mode){','function startPage(mode){\n $("choose30").value="";')
patch('function article(top=true){','function article(top=true){\n $("choose30").value=tab===0&&second<0&&indices[0]===0?"2":tab===0&&[30,31].includes(indices[0])&&indices[0]+second===61?"1":"";')
patch('function drawIndia(c){','function drawIndia(c){\n if(c.closest(".coast30"))return map30(c)')
patch('<div id=scope232></div>', '<div id=scope232></div><div id=routes30></div>')
patch(" $('scope232').textContent=overview232()", """ if($('routes30'))$('routes30').innerHTML=modern30()&&overview232()&&includeOrigins?`<div class="routeStudy30"><div><h3>1492</h3><p>Families crossed from Castile into Portugal after the expulsion order.</p></div><div><h3>1492–1550</h3><p>The arcs to Tétouan and Salonika summarize regional movements over decades. They omit intermediate stops.</p></div></div>`:''
 $('scope232').textContent=overview232()""")
patch(" $('scope232').textContent=p.names", " if($('routes30'))$('routes30').innerHTML=''\n $('scope232').textContent=p.names")

Path('Atlas-V30.html').write_text(s)

