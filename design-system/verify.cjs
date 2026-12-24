const $=()=>({content:{querySelector:()=>({outerHTML:"<p>sources</p>"})}})
const fs=require('fs'), assert=require('assert'), zlib=require('zlib')
let src=fs.readFileSync('Atlas-System-Preview.html','utf8'),original=fs.readFileSync(fs.readFileSync('design-system/source.txt','utf8').trim(),'utf8')
const data=h=>h.split('const D= ')[1].split(', {loc,chapters')[0]
assert.equal(data(src),data(original))
let {all,loc}=JSON.parse(data(src)),P=all.profiles
let geo=h=>h.split('<script id=geo type="application/octet-stream">')[1].split('</script>')[0]
assert.equal(geo(src),geo(original));assert(JSON.parse(zlib.gunzipSync(Buffer.from(geo(src),'base64'))).length)
let idx=30,second=31,pins=[],strandsOf=i=>P[i].formation.map(j=>all.formation[j]),tickYear=n=>n<0?n+1:n
let papers=all.histories,pair16=['#324e96','#71396d'],link=t=>t,btn=t=>t,paperButton=t=>'paper'+t,ic=()=>'',compare26=()=>'<span>study info</span>',pairGraphic=()=>'<div>historical timeline</div>',sources=()=>'<span>sources</span>',document={documentElement:{classList:{add(){}}}}
let funcs=['indiaStory','india15','relationships15'].map(f=>{let s=src.slice(src.lastIndexOf('function '+f+'('));return s.slice(0,s.indexOf('\nfunction '))}).join('\n')
eval(funcs+'\n'+(fs.readFileSync('design-system/atlas.js','utf8')+'\n'+src.slice(src.indexOf('const root30='),src.lastIndexOf('restore();loadPolities()')))+`
for(const side of [30,31]){
 idx=side;second=61-side
 const html=coast30()
 assert(!html.includes('undefined'))
 assert(html.indexOf('Recorded presence')<html.indexOf('Teachers between'))
 assert(html.indexOf('historical timeline')<html.indexOf('DNA'))
 for(const s of ['Teaching and community life','Cochin study · Discussion','Bene Israel study · Fig','Recorded presence','Genome-wide samples','18 participants','21 participants','When did ancestors mix','ALDER','Compare languages','Compare ancestry dates'])assert.equal(html.split(s).length,2,s)
 for(const t of ['div','section','button'])assert.equal(html.split('<'+t).length,html.split('</'+t+'>').length,t)
 assert(html.indexOf(P[idx].community)<html.indexOf(P[second].community))
 console.log('India order and evidence OK',side)
}
idx=0;second=-1
const ash=ash30(P[0]);assert.equal(ash.split('class=row30').length,6)
assert(!/NaN|undefined/.test(ash))
for(const [i,e] of strandsOf(0).entries()){assert(ash.includes(e.title));assert(ash.includes('showStage('+i+')'))}
console.log('Ashkenaz OK',strandsOf(0).length)
`)
console.log('Original data and compressed geography unchanged')
let devicePixelRatio=2,land={},widths=[288,350,440,650,820]
eval((fs.readFileSync('design-system/atlas.js','utf8')+'\n'+src.slice(src.indexOf('const root30='),src.lastIndexOf('restore();loadPolities()')))+`
for(const width of widths){
 const marks=[]
 const g=new Proxy({fillText(label,x,y){assert(x>=0&&x+label.length*8<width&&y>=0&&y<224);marks.push(label)}},{get(t,k){return t[k]||(()=>{})}})
 map30({clientWidth:width,clientHeight:224,getContext:()=>g})
 assert.equal(marks.length,3)
}
console.log('India map coordinate checks OK',widths)
`)
assert(src.includes('modern30()&&overview232()&&includeOrigins'))
assert(src.includes('onclick="switch30(false)"')&&src.includes('onclick="switch30(true)"'))
