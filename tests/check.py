# SPDX-FileCopyrightText: 2025-2026 Kartikey Verma
# SPDX-License-Identifier: GPL-3.0-only
from pathlib import Path
import hashlib,json,struct,re,math,subprocess
def verify(manifest,optional=False):
 for line in Path(manifest).read_text().splitlines():
  digest,path=line.split('  ')
  if optional and not Path(path).exists():continue
  assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest,path
verify('licenses.sha256')
verify('hardware/SHA256SUMS',True)
data=json.loads(Path('hardware/pcb/board.json').read_bytes())
assert len(data['parts'])==77 and len(data['LINE'])==849 and len(data['VIA'])==75
with open('models/gltf/stalker.glb','rb') as f:
 assert f.read(4)==b'glTF'
 f.seek(12);size,kind=struct.unpack('<II',f.read(8))
 nodes={o['name']:o for o in json.loads(f.read(size))['nodes']}
for ref,p in data['parts'].items():
 node=nodes[ref];x,y,z=node['translation']
 assert p['assembly'] and abs(x-(p['x']-2065)*.0254)<.0001 and abs(z+(p['y']-2060)*.0254)<.0001,ref
 a=math.radians(p['angle'])/2
 u,v,w,q=node.get('rotation',[0,0,0,1])
 assert abs(abs((u*math.cos(a)-w*math.sin(a)) if p['side']==2 and ref not in ('M1','M3') else (q*math.cos(a)+v*math.sin(a)))-1)<.00001,ref
for pin,ref in zip([2,1,3,39],['Q2','Q3','Q4','Q5']):
 assert data['parts'][ref]['nets']['1']=='GPIO'+str(pin)
for path in subprocess.check_output(['git','ls-files','-z']).decode().split('\0'):
 if not path:continue
 p=Path(path);raw=p.read_bytes()
 assert len(raw)<25000000 and not re.search(rb'gh[pousr]_[A-Za-z0-9]{32}|github_pat_[A-Za-z0-9_]{35}|-----BEGIN (?:RSA |OPENSSH )?PRIVATE KEY-----|C:\\Users\\',raw),path
 if p.suffix in ['.py','.tsx','.ts','.css','.cpp','.ini','.yml','.html']:
  assert b'SPDX-License-Identifier: GPL-3.0-only' in raw,path
 if p.suffix=='.md':
  s=raw.decode('utf8')
  assert s.strip() and s.count(chr(96)*3)%2==0,path
  for link in re.findall(r'\]\(([^)]+)\)',s):
   if not link.startswith(('https://','#')):assert (p.parent/link.split('#')[0]).exists(),(path,link)
print('Integrity, model transforms, license headers, local links and basic sensitive-string scan passed')
