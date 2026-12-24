const fs=require('node:fs'), assert=require('node:assert/strict'), vm=require('node:vm')
const AtlasTokens=require('../design-system/tokens.json'), c=AtlasTokens.cartography
const camera={layer:{},z:4,dx:25,dy:-8}, buttons={},calls=[]
const world=vm.createContext({AtlasTokens,placeName:'Mainz',regions13:new Set(['Castile']),
 document:{documentElement:{classList:{toggle(){}}},querySelectorAll:q=>q.includes('canvas')?[{parentElement:{querySelector:()=>null}}]:[]},
 $:id=>id==='mini18'?null:{setAttribute:(attr,v)=>buttons[id]=v},
 cameras241:{get:()=>camera},cv:{isConnected:true},coast91:{},draw:()=>calls.push('main'),paint24:()=>calls.push('inset'),drawIndia(){}})
vm.runInContext(fs.readFileSync('studies/v31/maps.js','utf8'),world)
for(const v of [false,true]){
 world.style31(v)
 assert.equal(buttons.new30,String(v))
 assert.equal(buttons.old30,String(!v))
 assert.deepEqual(camera,{layer:null,z:4,dx:25,dy:-8})
 assert.equal(world.coast91,null)
}
assert.equal(calls.join(','),'main,inset,main,inset')
assert.deepEqual(['Mainz','Troyes','London','Lisbon','Castile'].map(n=>world.rank31(n,['Troyes'],new Set(['London']))),[0,1,2,3,4])
assert.equal(new Set(c.territories).size,10)
function light(hex){
 const [r,g,b]=hex.slice(1).match(/../g).map(x=>parseInt(x,16)/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4)
 return .2126*r+.7152*g+.0722*b
}
for(const bg of [...c.territories,c.water,c.halo])for(const ink of [c.label,c.scale,c.polity])assert((light(bg)+.05)/(light(ink)+.05)>=4.5,ink+' on '+bg)
for(const lat of [0,40,68])for(const z of [2,15,200,10000])for(const inset of [false,true]){
 const {len,tag}=world.distance31(350,z,.8,lat,inset)
 const distance=parseFloat(tag.replace(',',''))*(tag.endsWith('km')?1:.001)
 assert(Math.abs(len*111.195*Math.cos(lat*Math.PI/180)/(z*.8)-distance)<.00001)
 assert(len>0&&len<=67)
}
assert.equal(world.distance31(110,1,1,0),null)
console.log('Cartography contrast, priorities, scale and camera checks passed')
