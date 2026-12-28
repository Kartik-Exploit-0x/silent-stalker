# SPDX-FileCopyrightText: 2025-2026 Kartikey Verma
# SPDX-License-Identifier: GPL-3.0-only
import json,shapely as s, pathlib
pathlib.Path('.work').mkdir(exist_ok=True)
b=json.load(open('hardware/pcb/board.json'))
p=s.Polygon(b['outline']).buffer(0).simplify(.12)
for x,y,_,_,_,_,h,*_ in b['pads']:
 if h:p=p.difference(s.Point(x,y).buffer(h['width']/2,quad_segs=8))
for v in b['VIA']:p=p.difference(s.Point(v['centerX'],v['centerY']).buffer(v['holeDiameter']/2,quad_segs=3))
p=s.orient_polygons(p)
json.dump([[list(t.exterior.coords)[:3] for t in s.constrained_delaunay_triangles(p).geoms],[list(r.coords) for r in [p.exterior,*p.interiors]]],open('.work/surface.json','w'))
