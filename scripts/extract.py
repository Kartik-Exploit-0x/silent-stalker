# SPDX-FileCopyrightText: 2025-2026 Kartikey Verma
# SPDX-License-Identifier: GPL-3.0-only
"""Read native mil coordinates. Run from repository root with private sources present."""
from pathlib import Path
import zipfile, json, math, hashlib, openpyxl, pymupdf, cmath
from collections import defaultdict
root=Path('hardware')
def source(ext):return next(root.glob('*/*.'+ext))
files=[source('epro2'),source('xlsx'),*sorted(root.glob('*/*.pdf'))]
Path('hardware/SHA256SUMS').write_text(''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.as_posix()+'\n' for f in files))
z=zipfile.ZipFile(files[0])
assert z.testzip() is None
docs=defaultdict(list)
devices={}
for line in z.read('MINI CAM DRONE.epru').decode().splitlines():
 if '||' not in line:continue
 a,b=line.split('||',1)
 a=json.loads(a)
 if not b.startswith('{'):continue
 b=json.JSONDecoder().raw_decode(b)[0]
 k=a['type']
 if k=='DOCHEAD':d=b['uuid'] if b['docType']=='FOOTPRINT' else b['docType']
 if d=='DEVICE' and k=='DOCHEAD':device=b['uuid']
 if d=='DEVICE' and k=='META':devices[device]=b['attributes']
 docs[d,k].append((a.get('id'),b))
def get(k):return docs['PCB',k]
attrs=defaultdict(dict)
for i,b in get('ATTR'):attrs[b['parentId']][b['key']]=b['value']
bom={}
for n,q,v,r,f,*_ in list(openpyxl.load_workbook(files[1]).active.values)[1:]:
 if n:
  assert len(r.split(','))==q
  for ref in r.split(','):bom[ref]=(v,f)
assembly=pymupdf.open(next(root.glob('assembly/*.pdf')))
schematic=pymupdf.open(next(root.glob('schematics/*.pdf')))[0].get_text()
parts={};edges=[];pads=[]
def edge(path,transform=complex):
 a=complex(*path[:2]);p=[a]
 if path[2]=='ARC':
  t=math.radians(path[3]);b=complex(*path[4:])
  c=(a+b)/2+(b-a)*.5j/math.tan(t/2)
  n=math.ceil(abs(path[3])/3)
  p.extend(c+(a-c)*cmath.exp(1j*t*i/n) for i in range(1,n+1))
 else:p.extend(complex(x,y) for x,y in zip(path[3::2],path[4::2]))
 edges.append([transform(v.real,v.imag) for v in p])
for i,b in get('POLY'):edge(b['path'])
for i,b in get('COMPONENT'):
 a=attrs[i];r=a['Designator'];device=devices[a['Device']]
 fp=a.get('Footprint',device.get('Footprint'))
 side=b['layerId'];angle=b['angle']
 def pos(x,y):return complex(b['x'],b['y'])+complex(x,y if side==1 else -y)*cmath.exp(1j*math.radians(angle))
 for _,p in docs[fp,'POLY']:
  if p['layerId']==11:edge(p['path'],pos)
 for _,p in docs[fp,'PAD']:
  xy=pos(p['centerX'],p['centerY']);s=p['defaultPad']
  pads.append([xy.real,xy.imag,side,angle+(1 if side==1 else -1)*p['padAngle'],s.get('width',0),s.get('height',0),p['hole'],r,p['num']])
 alias={'IO2':'Green-yellowLed1','Boot':'Boot1'}.get(r,r)
 v,f=bom.get(alias,('8520 motor','motor mount'))
 parts[r]=dict(x=b['x'],y=b['y'],side=side,angle=angle,value=v,footprint=f,bom=alias if alias in bom else None,assembly=r in assembly[side-1].get_text().split(),model=device.get('3D Model Title'),nets={})
for i,p in get('PAD_NET'):
 _,cid,pin,*_=json.loads(i)
 parts[attrs[cid]['Designator']]['nets'][pin]=p['padNet']
assert set(bom)=={p['bom'] for p in parts.values()}-{None}
assert all(n in schematic for n in parts['U8']['nets'].values() if n.startswith('GPIO'))
outline=edges.pop();gaps=[]
while edges:
 gap,j,rev=min((abs(e[k]-outline[-1]),j,k) for j,e in enumerate(edges) for k in [0,-1])
 e=edges.pop(j);gaps.append(gap)
 outline.extend(e[::-1] if rev else e)
gaps.append(abs(outline[0]-outline[-1]))
print('gaps mil',sorted(gaps)[-9:],len(pads),len(outline),[r for r,p in parts.items() if not p['assembly']])
print('holes',str([p[6] for p in pads if p[6]])[:220])
data=dict(parts=parts,outline=[[v.real,v.imag] for v in outline],gaps=gaps,pads=pads,**{k:[b for i,b in get(k)] for k in ['LINE','ARC','VIA','PAD','LAYER_PHYS']})
(root/'pcb/board.json').write_text(json.dumps(data,indent=1))
