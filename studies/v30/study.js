const root30=document.documentElement
root30.classList.add('edition30')
function modern30(){return root30.classList.contains('edition30')}
function open30(i){
 if(+i===1){group=-1;compareIndia()}
 else if(+i===2)visit(0,0)
 else{pins=[];areaPick=focusId=traceTarget=-1;placeName='';lens=0;reading=true;spanYears=500;borders=includeOrigins=true;explore(1492)}
 scrollTo(0,0)
}
function switch30(on){
 if(modern30()===on)return
 const y30=scrollY,activeStage=stage
 root30.classList.toggle('edition30',on)
 $('old30').setAttribute('aria-pressed',!on);$('new30').setAttribute('aria-pressed',on)
 if(pageMode==='article'){
  render(false)
  if(tab===0&&second<0&&idx===0&&activeStage!==stage)showStage(activeStage,false)
 }else if(pageMode==='home'){parallelAt(when,false,false)}
 window.dispatchEvent(new Event('resize'));scrollTo(0,y30)
}
function coast30(){
 const ids=[idx,second],cols=f=>ids.map(f).join('')
 const original=indiaStory(true)
 const divs=original.slice(original.indexOf('<div class=cap>Recorded'),original.indexOf('<div class=cap>Genome'))
 const chart='<div class=duo>'+original.slice(original.indexOf('<div class=cap>Genome'),original.lastIndexOf('</section>'))
 const historyText=india15()
 const [teach,genes,limits]=historyText.match(/<p>.*?<\/p>/gs)
 const [hist,...papers30]=historyText.match(/<a .*?<\/a>/gs)
 const relation=relationships15(idx,second)
 const related30=relation.slice(relation.indexOf(historyText)+historyText.length,relation.lastIndexOf('<p>Compare language'))
 const compareRow=(key,label)=>'<div class=cap>'+label+'</div>'+cols(p=>'<div>'+(key==='sources'?sources(P[p].sources):P[p][key])+'</div>')
 return `<div class=bar><small>Community comparison</small><div class=row>${btn('Swap','swap()')+btn('Close','visit(0,idx)','close')}</div></div>
 <div class="duo pair">${cols((p,i)=>'<button onclick="picker('+(i?2:3)+')">'+P[p].community+ic('search')+'</button>')}</div>
 <section class="coast30"><h1>What connected two Jewish communities on India’s western coast?</h1>
 <div class="coastGrid"><canvas class="locator" role="img" aria-label="The Konkan coast lies north of Kochi on the Malabar coast, along the Arabian Sea."></canvas>
 <div class="read30"><small>01　 Language &amp; place</small>${cols((p,i)=>'<div style="--local:'+pair16[i]+'"><h3>'+P[p].community+'</h3>'+(p===30?'Konkan · Marathi':'Malabar · Judeo-Malayalam')+'</div>')}
 <button onclick="go21(16,17,1850)">Compare languages →</button></div></div>
 <div class=duo>${divs+compareRow('culture','Language and culture')}</div>
 <section class="essay30"><small>02　 Historical contact</small><h2>Teachers between two coasts</h2>${teach+hist+related30}</section>
 <div class=duo>${pairGraphic()}</div>
 <section class="essay30 india"><small>03　 Genetic evidence</small><h2>What can shared DNA tell us?</h2>${genes+limits+papers30.join('　')}<p><button onclick="go20(6)">Compare ancestry dates →</button></p>${chart}</section>
 <div class=duo>${compare26(idx,second)+Object.entries({evidence:'Evidence type',sample:'Study sample or estimate',ancestry:'Ancestry and relatedness',contact:'Mixing and contact',founders:'Founder effects and isolation',limits:'Limits of the evidence',sources:'Sources'}).map(([k,v])=>compareRow(k,v)).join('')}</div></section>`
}
function map30(c){
 const g=c.getContext('2d'),u=c.clientWidth||320,v=c.clientHeight||260,z=Math.min(v/16,u/19),d=Math.min(devicePixelRatio||1,3)
 c.width=u*d;c.height=v*d;g.scale(d,d)
 g.fillStyle='#e1ecee';g.fillRect(0,0,u,v);g.save();g.translate(u*.48-75*z,14*z+v/2);g.scale(z,z);g.fillStyle='#efece0';g.fill(land,'evenodd');g.strokeStyle='#809292';g.lineWidth=.8/z;g.stroke(land);g.restore()
 g.fillStyle='#476367';g.font='italic 14px Georgia';g.fillText('Arabian Sea',u*.09,v*.57)
 ;['Konkan','Kochi'].forEach((n,i)=>{
 const [a,b]=loc[n],l=(a-75)*z+u*.48,t=(14-b)*z+v/2
 g.fillStyle=pair16[i===+(second===30)?0:1];g.strokeStyle=g.fillStyle;g.beginPath();g.arc(l,t,4.5,0,7);g.fill()
 g.beginPath();g.moveTo(l,t);g.lineTo(l+17,t-17);g.lineTo(l+28,t-17);g.stroke();g.font='bold 14px system-ui';g.fillText(n,l+33,t-12)
 })
}
function ash30(p){
 const list=strandsOf(0),lo=Math.min(...list.map(o=>tickYear(o.a))),hi=Math.max(...list.map(o=>tickYear(o.b)))
 const x30=t=>100*(tickYear(t)-lo)/(hi-lo)
 return `<section class="ash30"><h2>When did Ashkenaz become Ashkenaz?</h2><p>${p.culture}</p>
 <div class=axis30><small>Formation accounts</small><span>Open a period on the map ↓</span></div>
 ${list.map((o,i)=>`<button class=row30 aria-pressed="${i===0}" onclick="showStage(${i})"><span>${o.a<0?Math.abs(o.a)+'–'+Math.abs(o.b)+' BCE':o.a+'–'+o.b}</span><strong>${o.title}</strong><i><b style="left:${x30(o.a)}%;width:${x30(o.b)-x30(o.a)}%"></b></i></button>`).join('')}
 <div class="caption30">The bars show the periods covered by these accounts. Earlier settlements provide context. They do not establish a continuous family line from Rome to the Rhineland.</div>
 ${link((pins.includes(idx)?'Unpin from':'Pin to')+' parallel histories','pinProfile(idx)')}</section>`
}
