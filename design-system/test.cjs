const assert=require('node:assert/strict')
const scale=AtlasGraphics.domain(-2,2)
assert.deepEqual([-2,-1,1,2].map(scale),[0,1/3,2/3,1])
for(const i of [0,3,-3,1.1])assert.throws(()=>scale(i))
assert.throws(()=>AtlasGraphics.route('fiction'))
assert.throws(()=>AtlasGraphics.color('unassigned'))
assert.notEqual(AtlasGraphics.color('pair-a'),AtlasGraphics.color('pair-b'))
for(const [k,r] of Object.entries(AtlasTokens.routes)){
 let depth=0,lines=[]
 const ctx=new Proxy({save(){depth++},restore(){depth--},setLineDash(x){lines.push(x)}},{get(o,k){return o[k]??(()=>{})}})
 AtlasGraphics.draw(ctx,k,0,0,60,0)
 assert.equal(depth,0);assert(lines.some(x=>JSON.stringify(x)===JSON.stringify(r.dash)))
 const svg=AtlasGraphics.key(k)
 assert(svg.includes(r.name)&&svg.includes(AtlasGraphics.color(r.role)))
}
for(const k in AtlasTokens.type)assert(!/NaN|undefined/.test(AtlasGraphics.font(k)))
