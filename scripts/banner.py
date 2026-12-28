# SPDX-FileCopyrightText: 2025-2026 Kartikey Verma
# SPDX-License-Identifier: GPL-3.0-only
from PIL import Image, ImageDraw, ImageFont
bg=Image.new('RGB',(1600,620),'#071524');d=ImageDraw.Draw(bg)
for i in range(0,1600,44):d.line((i,0,i,620),'#0c2031')
for j in range(0,620,44):d.line((0,j,1600,j),'#0c2031')
im=Image.open('media/renders/hero.png').convert('RGBA');im.thumbnail((1000,620));bg.paste(im,(580,0),im)
for x,y,s,n,c in [(80,76,'K V    /    R O B O T I C S     +     V1.0',22,'#6cd9ed'),(70,150,'SILENT',120,'#edf8ff'),(70,266,'STALKER',120,'#edf8ff'),(80,462,'Engineered from scratch. Open by design.',26,'#a5bdcc')]:
 d.text((x,y),s,fill=c,font=ImageFont.truetype('arialbd.ttf',n))
bg.save('media/banners/hero.webp',quality=92)
