/* One route vocabulary for canvas, accessible keys and SVG. */
const AtlasGraphics=(()=>{
 const color=k=>{const v=AtlasTokens.primitive.colors[AtlasTokens.semantic[k]];if(!v)throw Error('Unknown color role '+k);return v}
 const route=k=>{const r=AtlasTokens.routes[k];if(!r)throw Error('Unknown atlas route '+k);return {...r,color:color(r.role),dash:[...r.dash]}}
 function font(k,compact=false,size=null){
  const r=AtlasTokens.type[k],n=size||Number((compact?r.compact:r.size).split(',')[0])
  return (k==='polity'?'italic ':'')+r.weight+' '+n+'px '+AtlasTokens.primitive.families[r.family]
 }
 const escape=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
 function key(k){
  const r=route(k),m=AtlasTokens.metrics
  const body=r.shape==='ring'?'<circle cx="22" cy="11" r="'+m.ring+'"/>':
   (r.shape==='band'?'<path d="M5 11H39" opacity=".2" stroke-width="'+m.band+'"/>':'')+'<path d="M3 11H40"/>'+(['arrow','band'].includes(r.shape)?'<path stroke-dasharray="none" d="M34 6L41 11L34 16"/>':'')
  return '<span class="at-key"><svg width="44" height="22" aria-hidden="true" viewBox="0 0 44 22" fill="none" stroke="'+r.color+'" stroke-linecap="round" stroke-width="'+m.route+'" stroke-dasharray="'+(r.dash.join(' ')||'none')+'">'+body+'</svg>'+escape(r.name)+'</span>'
 }
 function draw(g,k,x,y,u,v){
  const r=route(k),m=AtlasTokens.metrics,len=Math.hypot(u-x,v-y)
  g.save();g.translate(x,y);g.rotate(Math.atan2(v-y,u-x));g.lineCap='round';g.strokeStyle=r.color
  g.beginPath()
  if(r.shape==='ring')g.arc(0,0,m.ring,0,2*Math.PI)
  else{g.moveTo(0,0);g.lineTo(len,0)}
  g.setLineDash([])
  if(r.shape==='band'){g.save();g.globalAlpha*=.2;g.lineWidth=m.band;g.stroke();g.restore()}
  g.setLineDash(r.dash);g.lineWidth=m.route;g.stroke()
  if(['arrow','band'].includes(r.shape)&&len>=14){g.beginPath();g.setLineDash([]);g.moveTo(len-7,-5);g.lineTo(len,0);g.lineTo(len-7,5);g.stroke()}
  g.restore()
 }
 function domain(a,b){if(![a,b].every(Number.isInteger)||!a||!b||a>=b)throw RangeError('Use increasing historical years, omitting zero')
  const tick=y=>y<0?y+1:y
  return y=>{if(!Number.isInteger(y)||y===0||y<a||y>b)throw RangeError('Out of domain');return (tick(y)-tick(a))/(tick(b)-tick(a))}
 }
 return Object.freeze({color,route,key,font,draw,domain})
})()
