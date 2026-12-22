"""Run from the workspace after node scripts/export.cjs and with all page images in scans."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import csv
import json

root = Path(__file__).resolve().parent.parent
folder = root/'tmp'/'export'
tables = json.loads((folder/'archive.json').read_text(encoding='utf-8'))['datasets']
outfile = root/'Tehran-data.zip'
with ZipFile(outfile, 'w', compression=ZIP_DEFLATED) as z:
    z.write(root/'README.md', 'README.md')
    for filename in ('catalog.csv','archive.json'):
        z.write(folder/filename,filename)
    for d in tables:
        f = folder/(d['id']+'.csv')
        with f.open(encoding='utf-8-sig',newline='') as fi:
            rows=list(csv.reader(fi))
        assert len(rows)==1+len(d['rows'])+int('total' in d and d['total'] is not None),d['id']
        assert all(len(row)==len(rows[0]) for row in rows),d['id']
        z.write(f, 'csv/'+f.name)
files = [root/'index.html',root/'README.md',outfile,*root.glob('*.js'),*root.glob('*.css'),*root.glob('*.pdf')]
for sub in ['assets','data','scans','scripts']:
    files.extend(p for p in (root/sub).iterdir() if p.is_file())
for i in range(1,476):
    assert (root/'scans'/f'p-{i:03d}.png').stat().st_size>0
with ZipFile(root/'Tehran-Archive.zip','w',compression=ZIP_DEFLATED) as z:
    for f in files:
        z.write(f,'Tehran-Archive/'+f.relative_to(root).as_posix())
for f in [outfile,root/'Tehran-Archive.zip']:
    with ZipFile(f) as z:
        assert z.testzip() is None
        print(f.name,len(z.namelist()),'files,',f.stat().st_size,'bytes')
