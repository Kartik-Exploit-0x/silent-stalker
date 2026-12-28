# SPDX-FileCopyrightText: 2025-2026 Kartikey Verma
# SPDX-License-Identifier: GPL-3.0-only
import bpy as B, json, os, mathutils
from math import *
from pathlib import Path
B.ops.wm.read_factory_settings(use_empty=True)
S=B.context.scene
S.unit_settings.system='METRIC'
S.unit_settings.scale_length=.001
data=json.load(open('hardware/pcb/board.json'))
def mat(name,rgb,m=0,r=.38):
 o=B.data.materials.new(name);o.use_nodes=True
 p=o.node_tree.nodes.get('Principled BSDF')
 p.inputs['Base Color'].default_value=(*rgb,1)
 p.inputs['Metallic'].default_value=m;p.inputs['Roughness'].default_value=r
 return o
mask=mat('Midnight mask',(.008,.049,.073),.22)
core=mat('FR4',(.19,.13,.065))
silver=mat('Brushed steel',(.53,.58,.62),.85,.28)
tin=mat('Solder',(.42,.46,.51),.75,.22)
gold=mat('Illustrative gold pads',(.87,.47,.12),.75)
trace=mat('Masked routing',(.015,.11,.14),.42)
ic=mat('Moulded epoxy',(.016,.019,.025))
black=mat('Graphite nylon',(.026,.042,.062),.28)
white=mat('Ceramic',(.77,.83,.89))
tan=mat('MLCC',(.36,.22,.115))
cyan=mat('Ice',(.025,.63,.84),.3)
mm=.0254
def X(x):return (x-2065)*mm
def Y(y):return (y-2060)*mm
h=sum(p['thickness'] for p in data['LAYER_PHYS'])*mm/2
objects=[]
def mesh(name,v,f,materials,indices=None,bevel=0):
 m=B.data.meshes.new(name);m.from_pydata(v,[],f);m.update()
 o=B.data.objects.new(name,m);S.collection.objects.link(o)
 for ma in materials:m.materials.append(ma)
 if indices:
  for p,i in zip(m.polygons,indices):p.material_index=i
 if bevel:
  mod=o.modifiers.new('Radius','BEVEL');mod.width=bevel;mod.segments=2;mod.harden_normals=True
 objects.append(o);return o
tris,rings=json.load(open('.work/surface.json'))
v=[];f=[];idx=[];lookup={}
def point(xy,z):
 k=(*xy,z)
 if k not in lookup:lookup[k]=len(v);v.append((X(xy[0]),Y(xy[1]),z))
 return lookup[k]
for t in tris:
 for sign in (1,-1):
  p=[point(a,h*sign) for a in t]
  if (mathutils.Vector(v[p[1]])-mathutils.Vector(v[p[0]])).cross(mathutils.Vector(v[p[2]])-mathutils.Vector(v[p[0]])).z*sign<0:p.reverse()
  f.append(p);idx.append(0)
for ring in rings:
 for a,b in zip(ring,ring[1:]):f.append([point(a,-h),point(b,-h),point(b,h),point(a,h)]);idx.append(1)
board=mesh('PCB',v,f,[mask,core],idx)
def begin():
 global v,f,idx,mats
 v=[];f=[];idx=[];mats=[]
def prism(poly,z,height,ma):
 n=len(poly);j=len(v)
 for Z in [z-height/2,z+height/2]:v.extend((x,y,Z) for x,y in poly)
 f.extend([list(range(j,j+n))[::-1],list(range(j+n,j+2*n))])
 for i in range(n):
  a=j+i;b=j+(i+1)%n;f.append([a,b,b+n,a+n])
 if ma not in mats:mats.append(ma)
 idx.extend([mats.index(ma)]*(n+2))
def box(x,y,z,w,d,t,ma,a=0):
 prism([(x+i*cos(a)-j*sin(a),y+i*sin(a)+j*cos(a)) for i,j in [(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]],z,t,ma)
def disc(x,y,z,r,t,ma):
 prism([(x+r*cos(i*pi/24),y+r*sin(i*pi/24)) for i in range(48)],z,t,ma)
def finish(name,b=0):return mesh(name,v,f,mats,idx,b)
for layer,sign in [(1,1),(2,-1)]:
 begin()
 for l in data['LINE']+data['ARC']:
  if l['layerId']!=layer:continue
  x,y,u,w=X(l['startX']),Y(l['startY']),X(l['endX']),Y(l['endY'])
  box((x+u)/2,(y+w)/2,sign*(h+.009),hypot(u-x,w-y)+.045,l['width']*mm,.014,trace,atan2(w-y,u-x))
 for p in data['VIA']:
  x,y=X(p['centerX']),Y(p['centerY'])
  disc(x,y,sign*(h+.022),p['viaDiameter']*mm/2,.01,gold);disc(x,y,sign*(h+.03),p['holeDiameter']*mm/2,.01,ic)
 for x,y,s,a,w,d,hole,*_ in data['pads']:
  if (layer==s or hole) and w and d:box(X(x),Y(y),sign*(h+.045),w*mm,d*mm,.05,tin,radians(a))
 for p in data['PAD']:
  if p['layerId']==layer:box(X(p['centerX']),Y(p['centerY']),sign*(h+.05),p['defaultPad']['width']*mm,p['defaultPad']['height']*mm,.04,gold)
 finish('Routes'+str(layer))
for r,p in data['parts'].items():
 begin();fp=p['footprint'];s=1 if p['side']==1 else -1
 if r in ['M1','M2','M3','M4']:
  disc(0,0,0,4,19,silver);disc(0,0,-9.6,4,.9,black);disc(0,0,9.6,3.96,.8,tin)
  for z in [-8.5,8.5]:disc(0,0,z,4.06,.3,tin)
  disc(0,0,11,1.45,2,silver);disc(0,0,12.7,2.4,2,black);disc(0,0,13.8,.56,.4,silver)
  for k in [-1,1]:
   prism([(k*x,k*y) for x,y in [(1,-1),(8,-3),(16,-2.7),(24,-.8),(26,.8),(25,2),(17,3.6),(9,3),(1,1)]],12.7,.75,black)
   box(23*k,.8*k,13.1,.95,3.3,.06,cyan)
 elif r=='U8':
  box(0,0,.48,18,25.5,.9,ic);box(0,-2.8,1.85,15.6,17.8,2,silver)
  for i in range(6):
   box(-7+i*2.5,9.4,.96,.46,4,.06,gold);box(-5.75+i*2.5,11.2 if i%2==0 else 7.6,.96,2.5,.46,.06,gold)
  for i in range(14):
   for k in [-1,1]:box(8.64*k,8.89-i*1.27,.51,.74,.65,1,gold)
   box(-8.255+i*1.27,-12.4,.51,.65,.72,1,gold)
  for i in range(5):box(0,-6-i*.48,2.87,7-i*.63,.13,.03,ic)
 elif r=='USB1':
  box(0,0,1.65,9,7.3,3.15,silver);box(0,-3.68,1.65,8.36,.1,2.55,ic);box(0,-3.77,1.65,6.8,.13,.6,black)
  for i in range(12):box(i*.5-2.75,-3.86,1.8,.24,.1,.12,gold)
 elif r=='CARD1':
  box(0,0,.6,14,14,1,ic);box(0,0,1.23,14.3,14,.29,silver)
  for i in range(3):box(-4+i*3.8,2,1.4,1,4,.06,black)
 elif r=='U5':
  box(0,0,.7,15,4.3,1.3,white);box(0,1.3,1.18,13.4,1.7,.59,ic)
  for i in range(24):box(-5.75+i*.5,-2,.33,.22,1.5,.5,gold)
 elif r=='BUZZER1':
  box(0,0,1.5,7.5,7.5,3,black);disc(0,0,3.04,1.1,.12,ic)
 elif r.startswith('H'):
  box(0,0,1.26,5,2.5,2.5,ic)
  for i in [-1.27,1.27]:box(i,0,2.6,.64,.64,10,gold)
 elif r in ['Reset1','Boot','SW2','CN2']:
  box(0,0,.86,4.1,3,1.65,silver if r!='CN2' else white);box(0,0,1.98,2,1.6,.7,ic)
 elif r=='MPU-1':
  box(0,0,.51,4,4,.9,ic);disc(-1.4,-1.4,.97,.18,.02,tin)
  for i in range(6):
   for k in [-1,1]:
    box(k*1.95,i*.5-1.25,.15,.3,.24,.2,tin);box(i*.5-1.25,k*1.95,.15,.24,.3,.2,tin)
 elif fp.startswith(('SOT','ESOP')):
  w,d,n=(4.9,3.9,4) if r=='U1' else (4.5,2.5,3) if r=='U3' else (2.9,1.45,3)
  box(0,0,.72,w,d,1.2,ic);disc(-w*.36,-d*.27,1.33,.12,.02,tin)
  for i in range(n):
   for k in [-1,1]:
    if r in ('Q2','Q3','Q4','Q5') and ((k==1)!=(i==1)):continue
    box((i-(n-1)/2)*w/n,k*d*.58,.29,.33,.95,.45,tin)
 else:
  w,d=(4.4,2.8) if r.startswith('D') else (2,1.25) if '0805' in fp else (1.6,.8) if '0603' in fp else (1,.5)
  box(0,0,d*.36,w*.8,d,d*.7,tan if r.startswith('C') else white if 'LED' in fp else ic)
  for k in [-1,1]:box(k*w*.43,0,d*.34,w*.19,d,d*.66,tin)
  if r.startswith('D'):box(w*.22,0,d*.72,.35,d,.04,white)
 o=finish(r,.08 if r.startswith('M') or r=='U8' else .035)
 motor=r in ('M1','M2','M3','M4')
 o.location=(X(p['x']),Y(p['y']),0 if motor else s*h);o.rotation_euler=(pi if s<0 and not motor else 0,0,radians(p['angle']))
 o['ref']=r
# Separate engraving parented to shield
B.ops.object.text_add()
t=B.context.object;t.name='Mark';t.data.body='ESP32-S3';t.data.align_x='CENTER';t.data.size=2.5;t.data.materials.append(ic);t.location=(0,-2,2.89);t.parent=B.data.objects['U8']
B.ops.object.convert(target='MESH')
B.ops.export_scene.gltf(filepath=os.path.abspath('models/gltf/stalker.glb'),export_apply=True,export_extras=True)
S.render.engine='CYCLES';S.cycles.samples=6;S.cycles.use_denoising=True;S.cycles.max_bounces=4
S.render.resolution_x=1600;S.render.resolution_y=1000;S.render.resolution_percentage=100;S.render.film_transparent=True
S.world=B.data.worlds.new('Studio');S.world.use_nodes=True
nt=S.world.node_tree;env=nt.nodes.new('ShaderNodeTexEnvironment');env.image=B.data.images.load(str(Path(B.app.binary_path).parent / ('%s.%s'%B.app.version[:2]) / 'datafiles/studiolights/world/studio.exr'));env.image.pack();nt.links.new(env.outputs[0],nt.nodes.get('Background').inputs[0])
def aim(o,target):o.rotation_euler=(mathutils.Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
for xyz,c,power in [((-45,-55,95),(1,.96,.88),100000),((50,45,40),(.23,.72,1),90000),((0,-30,-85),(.55,.75,1),90000)]:
 B.ops.object.light_add(type='AREA',location=xyz);l=B.context.object;l.data.energy=power;l.data.color=c;l.data.size=85;aim(l,(0,0,0))
B.ops.object.camera_add();cam=S.camera=B.context.object;cam.data.clip_end=1500;cam.data.type='ORTHO'
def render(name,xyz,width,target=(0,0,0)):
 cam.location=mathutils.Vector(target)+mathutils.Vector(xyz);aim(cam,target);cam.data.ortho_scale=width
 S.render.filepath=os.path.abspath('media/renders/'+name+'.png')
 if name=='hero':B.ops.wm.save_as_mainfile(filepath=os.path.abspath('models/blender/stalker.blend'))
 B.ops.render.render(write_still=True)
render('hero',(58,-135,95),201)
for name,xyz,w in [('top',(0,0,190),250),('bottom',(0,0,-190),250),('front',(0,-190,22),171),('rear',(0,190,22),171),('isometric',(-110,-110,110),202)]:render(name,xyz,w)
for name,r,w in [('esp32','U8',47),('imu','MPU-1',15),('driver','Q2',21),('camera','U5',36),('power','U1',31)]:
 render(name,(32,-67,-110 if r=='U5' else 110),w,B.data.objects[r].location)
for o in objects:
 if 'ref' in o:o.location.z+=32 if o.name=='U8' else 21 if o.name in ['M1','M2','M3','M4'] else 11 if o.location.z>0 else -16
render('exploded',(40,-160,76),211)
for o in objects:
 if 'ref' in o:o.hide_render=True
board.hide_render=True
B.data.objects['Routes1'].location.z+=8
render('layers',(36,-120,140),198)

