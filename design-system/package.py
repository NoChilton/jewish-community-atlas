from pathlib import Path
import zipfile
source=Path(Path('design-system/source.txt').read_text().strip())
files=[Path(p) for p in ['AGENTS.md','README.md','Makefile','.gitignore','index.html','Atlas-Design-System.html','Atlas-V31.html','Atlas-System-Preview.html','Atlas-V30-Comparison.html','dist/index.html','dist/SHA256SUMS']]+[source]
for directory in ['src','data','assets','docs','design-system','tests','studies','.github/workflows']:
 files.extend(sorted(p for p in Path(directory).rglob('*') if p.is_file() and not p.name.startswith('.') and '__pycache__' not in p.parts))
target='Atlas-Design-System.zip'
with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED,compresslevel=7) as z:
 for p in files:z.write(p,'Atlas-Design-System/'+p.as_posix())
with zipfile.ZipFile(target) as z:
 assert z.testzip() is None and len(z.namelist())==len(files)
print(len(files),'verified package entries')
