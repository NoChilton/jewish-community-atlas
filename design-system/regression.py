from pathlib import Path
import tempfile,subprocess,json,shutil
from html.parser import HTMLParser
class Inspect(HTMLParser):
 def __init__(self):
  super().__init__(); self.ids=[];self.links=[];self.keys=[]
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if 'data-key' in a:self.keys.append(a['data-key'])
  if t=='a' and a.get('href','').startswith('#'):self.links.append(a['href'][1:])
  if t in ('script','link','img') and ('src' in a or 'href' in a):raise AssertionError('External dependency')
guide=Inspect();guide.feed(Path('Atlas-Design-System.html').read_text())
assert len(guide.links)==9 and not set(guide.links)-set(guide.ids)
assert len(set(guide.ids))==len(guide.ids) and len(set(guide.keys))==9
assert {'word','role','specimen','feedback','routes','gray','backing','step','pin','year'}<=set(guide.ids)
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp);d=root/'design-system';shutil.copytree('design-system',d)
 input_path=Path((d/'source.txt').read_text().strip());(root/input_path).parent.mkdir(parents=True,exist_ok=True);shutil.copy(input_path,root/input_path)
 tokens=d/'tokens.json';raw=tokens.read_text()
 def reject(message):
  cp=subprocess.run(['python3','design-system/build.py'],cwd=root,capture_output=True,text=True)
  assert cp.returncode and message in cp.stderr,cp.stderr[-300:]
  tokens.write_text(raw)
 for chain,value,error in [(('semantic','text'),'ivory','fails contrast'),(('metrics','control'),22,'hit size'),(('routes','t','shape'),'arrow','incompatible direction'),(('type','prose','compact'),'10','type below floor')]:
  t=json.loads(raw);v=t
  for k in chain[:-1]:v=v[k]
  v[chain[-1]]=value;tokens.write_text(json.dumps(t));reject(error)
 with (root/input_path).open('a') as f:f.write('<style>.bad{color:#abcdef}</style>')
 reject('unregistered legacy addition')
print('Guide anchors, controls and offline dependencies passed. Five deliberate regressions rejected.')
