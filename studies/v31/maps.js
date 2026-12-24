const atlas31=AtlasTokens.cartography
let use31=true
function distance31(W,z,R,lat,inset=false){
 const rate=111.195*Math.cos(lat*Math.PI/180)/(z*R)
 if(!Number.isFinite(rate)||rate<=0||W<140)return null
 const goal=Math.min(inset?68:94,W*(inset?.17:.19))*rate
 const base=10**Math.floor(Math.log10(goal)),km=base*(goal/base>=5?5:goal/base>=2?2:1)
 return {len:km/rate,tag:km>=1?km.toLocaleString('en-US')+' km':Math.round(km*1000)+' m'}
}
function insetScale31(g,W,H,Z,R,Y,right){
 const dist=distance31(W,Z,R,Y,true)
 if(!dist)return null
 const {len,tag}=dist
 g.save();g.font=AtlasGraphics.font('axis');g.textBaseline='middle';g.textAlign='left'
 const width=Math.ceil(len+g.measureText(tag).width+22),x=right?W-width-5:5,y=H-26
 g.fillStyle=atlas31.halo;g.fillRect(x,y,width,21)
 g.translate(x+6,y+11);g.fillStyle=g.strokeStyle=atlas31.scale;g.lineWidth=1.25
 g.beginPath();g.moveTo(0,-4);g.lineTo(0,1);g.lineTo(len,1);g.lineTo(len,-4);g.stroke()
 g.fillRect(0,-2,len/2,3);g.fillText(tag,len+7,0);g.restore()
 return [x-3,y-3,x+width+3,H]
}
function rank31(n,focus,featured){
 return n===placeName?0:focus?.includes(n)?1:featured.has(n)?2:regions13.has(n)?4:3
}
function style31(value){
 use31=value
 document.documentElement.classList.toggle('v31',value)
 $('old30').setAttribute('aria-pressed',String(!value))
 $('new30').setAttribute('aria-pressed',String(value))
 coast91=null
 document.querySelectorAll('.card24 canvas').forEach(c=>{let a=cameras241.get(c);if(a)a.layer=null
  const key=c.parentElement.querySelector('.key28')
  if(key)key.outerHTML=symbol28(panels24[c.dataset.map].kind)
 })
 if(cv?.isConnected)draw()
 paint24()
 if($('mini18'))draw18()
 document.querySelectorAll('.locator').forEach(drawIndia)
}
