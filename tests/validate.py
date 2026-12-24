import json,hashlib
from pathlib import Path
original=Path('dist/index.html').read_text()
def extract(s,first,last):return s.split(first,1)[1].split(last,1)[0]
for f in ['Atlas-V30.html','Atlas-V31.html','Atlas-System-Preview.html']:
 page=Path(f).read_text()
 for first,last in [('const D= ',', {loc,chapters'),('<script id=geo','</script>')]:
  if extract(page,first,last)!=extract(original,first,last):raise ValueError(f+' differs from atlas data')
if 'proof30' in original or 'prepareReview' in original:raise ValueError('Review toolbar in distribution')
files=['dist/index.html','Atlas-V30.html','Atlas-V30-Comparison.html','Atlas-V31.html','Atlas-System-Preview.html','Atlas-Design-System.html']
Path('dist/SHA256SUMS').write_text(''.join(hashlib.sha256(Path(f).read_bytes()).hexdigest()+'  '+f+'\n' for f in files))
print('Data parity and release separation passed')
