# SPDX-FileCopyrightText: 2025-2026 Kartikey Verma
# SPDX-License-Identifier: GPL-3.0-only
"""Render silent inspection films from the uncompressed Blender GLB."""
import moderngl as gl,numpy as np,struct,json,subprocess as sp,imageio_ffmpeg as ff
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from math import *
from functools import lru_cache
W,H=960,540
ctx=gl.create_standalone_context()
fb=ctx.simple_framebuffer((W,H));fb.use();ctx.enable(gl.DEPTH_TEST)
prog=ctx.program(vertex_shader="""#version 330
in vec3 v,n,c;in float lift;uniform mat3 view;uniform float spread;
out vec3 normal,col;
void main(){vec3 p=view*(v+vec3(0,lift*spread,0));gl_Position=vec4(p.x/116.,p.y/65.25,-p.z/200.,1);normal=view*n;col=c;}
""",fragment_shader="""#version 330
in vec3 normal,col;out vec4 frag;
void main(){vec3 n=normalize(normal);float a=max(0.,dot(n,normalize(vec3(-.4,.7,.65))));float b=pow(max(0.,dot(n,normalize(vec3(.45,.3,.85)))),16);frag=vec4(sqrt(col*(.48+1.2*a))+.33*b+vec3(.03,.13,.19)*pow(1.-abs(n.z),3),1);}
""")
f=open('models/gltf/stalker.glb','rb');f.seek(12);length=struct.unpack('<II',f.read(8))[0];g=json.loads(f.read(length));f.read(8);raw=f.read()
def array(i):
 a=g['accessors'][i];b=g['bufferViews'][a['bufferView']]
 return np.frombuffer(raw,{5123:'<u2',5125:'<u4',5126:'<f4',5121:'u1'}[a['componentType']],a['count']*(3 if a['type']=='VEC3' else 1),b.get('byteOffset',0)+a.get('byteOffset',0))
verts=[];loc={}
for o in g['nodes']:
 if 'mesh' not in o:continue
 r=o['name'];t=np.array(o.get('translation',[0,0,0]),float)
 if r=='Mark':t+=[0,.8,-11.176]
 x,y,z,w=o.get('rotation',[0,0,0,1]);q=np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
 R=(np.eye(3)+2*w*q+2*q@q).T
 lift=36 if r in ['U8','Mark'] else 23 if r in ('M1','M2','M3','M4') else -23 if r=='U5' else 14 if t[1]>0 else -12 if t[1]<0 else 0
 loc[r]=(t,lift)
 for p in g['meshes'][o['mesh']]['primitives']:
  a=p['attributes'];i=array(p['indices']);v=array(a['POSITION']).reshape(-1,3)@R+t;n=array(a['NORMAL']).reshape(-1,3)@R
  col=g['materials'][p['material']]['pbrMetallicRoughness']['baseColorFactor'][:3]
  verts.append(np.column_stack((v,n,np.tile([*col,lift],(len(v),1))))[i])
vao=ctx.vertex_array(prog,[(ctx.buffer(np.vstack(verts).astype('f4')),'3f 3f 3f 1f','v','n','c','lift')])
@lru_cache(None)
def font(sz):return ImageFont.truetype('arialbd.ttf',sz)
ice='#e3f3ff';blue='#53d9ff'
def label(d,x,y,s,size=18,color=ice):d.text((x,y),s,font=font(size),fill=color)
def frame(k,t):
 ang=2*pi*t if k=='inspection' else .85-t*.76
 pitch=.65 if k!='assembly' else .46
 a,b,c,d=cos(ang),sin(ang),cos(pitch),sin(pitch)
 view=np.array([[a,0,-b],[-b*d,c,-a*d],[b*c,d,a*c]])
 if k=="assembly":view*=.78
 spread=min(1,t*3,(1-t)*3);spread=spread*spread*(3-2*spread) if k=='assembly' else 0
 fb.clear(.022,.054,.094);prog['view'].write(view.T.astype('f4').tobytes());prog['spread'].value=spread;vao.render()
 im=Image.frombytes('RGB',(W,H),fb.read(components=3)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
 if k=='intro':im=Image.blend(Image.new('RGB',im.size),im,min(1,t*2.6))
 dr=ImageDraw.Draw(im)
 if k=='intro' and t>.43:
  label(dr,36,398,'SILENT STALKER',54);label(dr,39,468,'Open-source micro-drone platform',21,blue)
 if k=='assembly':
  label(dr,30,24,'Assembly study',19,blue)
  if spread>.6:
   for r,x,y in [('U8',110,88),('MPU-1',90,184),('U5',110,429),('M2',785,370),('USB1',755,455)]:
    v,l=loc[r];u,w,_=view@(v+[0,spread*l,0]);pt=(480+u*W/232,270-w*W/232)
    dr.line([pt,(x,y+23)],fill=blue,width=1);dr.circle(pt,3,blue);label(dr,x,y,r)
 if k=='architecture':
  dr.rectangle((0,0,W,H),'#071626');label(dr,46,53,'Electrical paths',39);label(dr,47,111,'Concept only   /   no measured waveforms',18,blue)
  for i,(s,n) in enumerate([('Cell','CN2'),('Switch','SW2'),('VOUT','U3 → 3V3'),('ESP32-S3','U8'),('IMU','MPU-1')]):
   x=51+182*i;label(dr,x,202,s,24);label(dr,x,237,n,17,blue)
   if i<4:dr.line((x,284,x+182,284),blue,2)
   dr.circle((x,284),5,ice)
  dr.line([(415,284),(415,416),(596,416)],blue,2);dr.line([(597,284),(597,416)],ice,2)
  label(dr,625,398,'Q2–Q5   /   H1–H4',23);label(dr,49,465,'Protection circuit under review. Keep power disconnected.',17)
  dr.circle((51+728*((t*3)%1),284),8,'white');dr.circle((597,284+132*((t*6)%1)),6,blue)
 if k=='journey':
  i=min(5,int(t*6));title=['Schematic','Board layout','Fabrication','Assembly','Diagnostics','Prototype'][i]
  if i<5:
   pic=stills[i];im.paste(pic,(370,96),pic)
  dr.rectangle((0,0,352,H),'#071626');label(dr,32,57,'MINI CAM DRONE   /   V1.0',16,blue)
  label(dr,32,205,title,36);label(dr,32,272,['27 October 2025','Native PCB data','Author-reported board','Placement study','Bench code only','Flight validation pending'][i],18)
  label(dr,32,470,'Illustration   /   '+str(i+1)+' of 6',16,blue)
 return im
out=Path('media/animations');out.mkdir(exist_ok=True)
exe=ff.get_ffmpeg_exe()
for k,duration in [('inspection',8),('intro',10),('assembly',18),('architecture',16),('journey',12)]:
 if k=='journey':
  stills=[]
  for r in ['layers','top','bottom','isometric','imu']:
   im=Image.open('media/renders/'+r+'.png').convert('RGBA');im.thumbnail((580,350));stills.append(im)
 if k=='journey':
  pic=Image.new('RGBA',(580,350),'#0b2034');pd=ImageDraw.Draw(pic);label(pd,25,30,'MPU-1   /   I²C schematic excerpt',22,blue)
  for j,(pin,net,pad) in enumerate([('24','GPIO47','SDA 24'),('25','GPIO48','SCL 23')]):
   y=140+85*j;pd.line((110,y,440,y),ice,2);label(pd,21,y-12,'U8.'+pin);label(pd,212,y-30,net,18,blue);label(pd,450,y-12,pad)
  stills[0]=pic
 fps=20;dest=str(out/k)
 proc=sp.Popen([exe,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x540','-r',str(fps),'-i','-','-threads','3','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',dest+'.mp4'],stdin=sp.PIPE)
 for i in range(fps*duration):
  im=frame(k,i/(fps*duration))
  if i==int(fps*duration*.69):im.save(dest+'.png');im.save(dest+'.webp')
  proc.stdin.write(im.tobytes())
 proc.stdin.close();assert proc.wait()==0
 for suffix,opts in [('webm',['-c:v','libvpx-vp9','-threads','3','-speed','5','-crf','30','-b:v','0']),('gif',['-vf','fps=10,scale=480:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer'])]:
  sp.run([exe,'-loglevel','error','-y','-i',dest+'.mp4',*opts,dest+'.'+suffix],check=True)
 print(k,flush=True)



