"""Build the offline document from independent application and data sources."""
import base64,gzip,json,re,subprocess
from pathlib import Path
src=Path('src/atlas.html').read_text()
for name in ['data/atlas.json','assets/geography.gz.b64','assets/land.path']:
 marker='@@'+name+'@@'
 if src.count(marker)!=1:raise ValueError('Expected one '+marker)
 raw=Path(name).read_text()
 if name.endswith('.json'):
  data=json.loads(raw)
  if '</script' in raw.lower():raise ValueError('Escape the closing script delimiter')
  for profile in data['all']['profiles']:
   for n in profile['formation']:
    if not 0<=n<len(data['all']['formation']):raise ValueError(profile['community'])
 elif name.endswith('b64'):
  records,lines=json.loads(gzip.decompress(base64.b64decode(raw.strip(),validate=True)))
  if not records or not lines:raise ValueError('Empty geography')
 elif not re.fullmatch(r'[MmLlZz0-9., +\nEe-]+',raw):raise ValueError('Invalid land path')
 src=src.replace(marker,raw)
subprocess.run(['node','--check'],input=src.split('<script>')[-1].split('</script>')[0].encode(),check=True)
Path('dist').mkdir(exist_ok=True)
Path('dist/index.html').write_text(src)
print(len(data['all']['profiles']),'profiles and',len(records),'geographic records')
