# SPDX-FileCopyrightText: 2025-2026 Kartikey Verma
# SPDX-License-Identifier: GPL-3.0-only
from pathlib import Path
import json,collections,hashlib
w=Path('website')
packages=json.loads((w/'package-lock.json').read_text())['packages']
rows=[];texts=[];missing=[]
for path,item in sorted(packages.items()):
 if not path: continue
 name=path.split('node_modules/')[-1]
 folder=w/path
 license=item.get('license')
 files=sorted([x for x in folder.glob('*') if x.is_file() and x.name.lower().startswith(('license','licence','notice','copying'))])
 if name=='webgl-constants':
  assert 'MIT License' in (folder/'LICENSE').read_text()
  license='MIT'
 assert license,(path,'unknown license')
 state='metadata only'
 if folder.exists():
  state=', '.join(f.name for f in files) or 'manifest only'
  if not files:missing.append(name)
 for f in files:
  texts.append(f"===== {name} {item['version']} / {f.name} =====\n"+f.read_text(encoding='utf8',errors='replace'))
 rows.append(f"| {name} | {item['version']} | {license} | {state} |")
Path('docs/dependencies.md').write_text('# Website dependency inventory\n\nIncludes optional platform builds. Evidence reflects the local installation. See [notices](../THIRD_PARTY_NOTICES.md).\n\n| Package | Version | License | Evidence |\n| --- | --- | --- | --- |\n'+'\n'.join(rows)+'\n',encoding='utf8')
Path('docs/npm-notices.txt').write_bytes(('\n\n'.join(texts)+'\n').encode())
print(len(rows),len(texts),missing)
