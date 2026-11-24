#!/usr/bin/env python3
from pathlib import Path
import gzip,shutil
root=Path(__file__).resolve().parents[1]
for p in root.rglob('*.gz'):
 out=p.with_suffix('')
 if out.exists():continue
 with gzip.open(p,'rb') as src,out.open('wb') as dst:shutil.copyfileobj(src,dst)
 print(out.relative_to(root))
