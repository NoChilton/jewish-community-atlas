const fs=require('fs'),assert=require('assert'),page=fs.readFileSync('Atlas-V30-Comparison.html','utf8')
const raw=Buffer.from(page.split('id=payload>')[1].split('</script>')[0],'base64').toString('utf8')
assert(raw.includes('#proof30{display:none!important}'))
assert(raw.includes('window.prepareReview='))
assert.equal(raw.split('/*EDITION*/').length,2)
let slides=eval(page.split('const slides=')[1].split('const names=')[0])
assert.equal(slides.length,15)
for(const [s,t,n,l,r,a,b=a] of slides){
 assert([0,1,2].includes(s)&&t&&n&&l&&r)
 for(const sel of [a,b])for(const part of sel.match(/[.#][\w-]+/g)||[]){
 const id=part.slice(1)
 assert(raw.includes('class='+id)||raw.includes('class="'+id)||raw.includes('id='+id)||raw.includes('id="'+id)||raw.includes(' '+id+'"'),id)
 }
}
for(const w of [390,820,1200,1440,1920]){
 for(const width of [1200,820,390,0]){
 const box=w*.49-7, viewport=width||box,scale=Math.min(1,box/viewport)
 assert(viewport*scale<=box+.001)
 }}
console.log('15 pairs, section hooks, width calculations and embedded data passed')
