// Run with @napi-rs/canvas installed. Render actual map functions with fixed test framing.
const fs=require('node:fs'),vm=require('node:vm'),zlib=require('node:zlib'),assert=require('node:assert/strict')
const {createCanvas,Path2D}=require('@napi-rs/canvas')
const source=fs.readFileSync('Atlas-V31.html','utf8').split('<script>').at(-1)
const lines=source.split('\n')
function line(prefix){const s=lines.find(l=>l.startsWith(prefix));if(!s)throw Error(prefix);return s}
function part(a,b){const i=source.indexOf(a),j=source.indexOf(b,i);assert(i>=0&&j>i,a);return source.slice(i,j)}
function fn(n){let i=source.indexOf('function '+n+'(');assert(i>=0,n);let s=source.slice(i,source.indexOf('\n',i));return s.trim().endsWith('}')?s:source.slice(i,source.indexOf('\n}',i)+2)}
const records=JSON.parse(zlib.gunzipSync(Buffer.from(fs.readFileSync('assets/geography.gz.b64','utf8'),'base64')))
const data=JSON.parse(fs.readFileSync('data/atlas.json'))
const ctx=vm.createContext({createCanvas,Path2D,land:new Path2D(fs.readFileSync('assets/land.path','utf8')),records:records[0],lines:records[1],loc:data.loc,origins:data.all.formation,document:{documentElement:{style:{setProperty(){}}},createElement:()=>createCanvas(2,2)},console})
const defs=[fs.readFileSync('design-system/atlas.js','utf8'),part('const atlas31=','const [baseTones'),line('const [baseTones'),line('const tones28'),line('const polityColor'),line('const tintIndex='),line('const abc='),line('const extra24='),line('const coord24='),line('const regions13='),line('const historic13'),line('const now13'),line('Object.assign(loc,{Lublin'),part('const panels24=[','let enlarged24='),part('const seas28=[','function water28'),line('const entityInk='),line('const lead24=')]
for(let n of 'xy drawBorders drawNames inside pathAt route13 kind16 openingRoute232 points23 cross28 routeBox28 label28 leader28 scale28 grid28 water28 name13 terrain241 marks24 frame24 borders241 paint24 coastline91 lensMarker paintOrigin mediterranean232'.split(' '))defs.push(fn(n))
defs.push(part('function draw(){labels15','function chart(){'))
defs.push(`
const routes16=Object.fromEntries(Object.keys(AtlasTokens.routes).map(k=>{const r=AtlasGraphics.route(k);return [k,[r.name,r.color,r.dash.join(' '),r.meaning]]}))
let cache=new Map(),batches241=new Map(),oldNames13=true,year=1492,when=1492,w,h,x,y,k,r,ctx,cv,boxes24=[],roads28=[],ticks28=[],hits=[],labels15=[],labelBoxes=[],waterLabels28=[],active=[],lastYear,visible=[],borders=true,exploring=true,filmBackground=null,lens=0,placeName='',areaPick=-1,focusId=-1,hoverPoint='',selected=-1,routes=[],includeOrigins=true,displaced23=[],allResults=[],coast91
const mapFormation=()=>[19,26,34].map(key=>({...origins[key],key})),edgeName=e=>e.nodes.join('-'),originScope=()=>false,overview232=()=>true,$=()=>null,clear91=()=>{},key23=()=>{},update13=()=>{},frame28=()=>[],enable241=()=>({z:1,dx:0,dy:0,fit:{}}),HTMLCanvasElement=createCanvas(2,2).constructor
const points={Toledo:0,Lisbon:4,Castile:0,Portugal:4,Tétouan:1,Salonika:0}
for(let n in points)points[n]=entityInk[points[n]]
function pointTags(n){return [[n,points[n]]]}
function render(width,height,modern,index){
 use31=modern;w=width;h=height;coast91=null;lastYear=null
 cv=createCanvas(w*2,h*2);ctx=cv.getContext('2d')
 const font=Object.getOwnPropertyDescriptor(Object.getPrototypeOf(ctx),'font')
 Object.defineProperty(ctx,'font',{get(){return font.get.call(this)},set(v){font.set.call(this,v.replace(/system-ui.*/, 'Arial').replace(/^650 /,'700 '))}})
 const labels=[],text=ctx.fillText.bind(ctx)
 ctx.fillText=(s,...args)=>{labels.push(s);text(s,...args)}
 if(index<0)mediterranean232()
 else{
 const p=panels24[index]
 Object.assign(cv,{clientWidth:w,clientHeight:h,dataset:{map:index},parentElement:{dataset:{year:p.at}}})
 paint24(cv)
 }
 const canvas=createCanvas(w*2,h*2),g=canvas.getContext('2d')
 g.fillStyle=modern?atlas31.water:'#dcebef';g.fillRect(0,0,w*2,h*2);g.drawImage(cv,0,0)
 return {canvas,labels}
}`)
// Skia's CSS parser reads weight 650 as a 650px size. Resolve to a supported weight on both sides.
vm.runInContext(defs.join('\n'),ctx)
const dir=process.argv[2]||'dist/maps'
fs.mkdirSync(dir,{recursive:true})
let pairs=[]
for(const [i,w,h,title,note] of [
 [-1,750,398,'Mediterranean · 1492','The political geography recedes behind the routes to Portugal, Tétouan and Salonika.'],
 [-1,355,320,'Mediterranean · narrow frame','The six priority places compete for less space. Compare label placement near the western edge.'],
 [0,380,176,'Iberia · 1492','A broken red arrow marks forced movement. Diamonds identify regions and dots locate towns.'],
 [5,380,176,'Northern France · 1070','Dotted study connections have no arrowheads.'],
 [2,380,176,'Italy and the Rhine · 1000','A broken gray line marks a disputed tradition.'],
 [10,380,176,'Poland–Lithuania · 1388','Political areas remain distinct behind sites of legal and communal history.'],
 [16,380,176,'Konkan coast · 1850','The broader stroke denotes regional movement. It carries no population estimate.'],
 [13,380,176,'Provence · 1550','Close views omit political borders beyond the reconstruction’s resolution.']
]){
 const images=[]
 for(const modern of [false,true]){
 const {canvas,labels}=ctx.render(w,h,modern,i)
 console.log(i,w,modern,labels.join(', '))
 const bytes=canvas.toBuffer('image/png')
 fs.writeFileSync(dir+'/'+i+'-'+w+'-'+Number(modern)+'.png',bytes)
 images.push(bytes.toString('base64'))
 }
 pairs.push({title,note,images,w,h})
}
fs.writeFileSync(dir+'/pairs.json',JSON.stringify(pairs))
const counts=vm.runInContext('panels24.map(p=>p.names.length)',ctx)
let count=0
for(const [i,n] of counts.entries())for(const w of [320,390,760]){
 const before=ctx.render(w,176,false,i).labels
 const after=ctx.render(w,176,true,i).labels
 assert(after.some(l=>/ (km|m)$/.test(l)))
 assert(after.length>=before.length,'lost labels at '+i+' / '+w)
 if(after.length<n+1)console.log('partial',i,w,after)
 count++
}
console.log(count,'regional comparisons across',counts.length,'panels')
