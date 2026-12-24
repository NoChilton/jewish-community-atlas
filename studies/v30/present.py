from pathlib import Path
import base64,subprocess
src=Path('Atlas-V30.html').read_text()
assert src.count('restore();loadPolities()')==1
src=src.replace('restore();loadPolities()',"""/*EDITION*/
window.prepareReview=function(subject,phase,reset){
 document.querySelectorAll('dialog[open]').forEach(d=>d.close())
 const valid=[pageMode==='home'&&overview232()&&includeOrigins&&lens===0,pageMode==='article'&&tab===0&&idx===30&&second===31,pageMode==='article'&&tab===0&&idx===0&&second<0]
 if(reset||!valid[subject])open30(subject)
 if(subject===2&&stage!==Math.max(0,phase))showStage(Math.max(0,phase),false)
 if($('read'))$('read').scrollTop=0
}
introSeen=true
restore();window.reviewReady=loadPolities()""")
src=src.replace('function remember(push=false){','function remember(push=false){return;').replace('function save11(){','function save11(){sync11();drawBar11();return;')
src=src.replace('</style><body>', '#proof30{display:none!important}html,body{scroll-behavior:auto!important}</style><body>')
out=Path('studies/v30/review.html').read_text().replace('PAYLOAD',base64.b64encode(src.encode()).decode())
for i,js in enumerate([out.split('<script>')[-1].split('</script>')[0],src.split('<script>')[-1].split('</script>')[0],src.replace('/*EDITION*/',"root30.classList.remove('edition30')").split('<script>')[-1].split('</script>')[0]]):
 subprocess.run(['node','--check'],input=js.encode(),check=True)
assert base64.b64decode(out.split('id=payload>')[1].split('</script>')[0]).decode()==src
Path('Atlas-V30-Comparison.html').write_text(out)
print(len(out))
