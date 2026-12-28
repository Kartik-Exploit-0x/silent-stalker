# SPDX-FileCopyrightText: 2025-2026 Kartikey Verma
# SPDX-License-Identifier: GPL-3.0-only
from pathlib import Path
import struct,zlib
from PIL import Image
def text(k,v):
 d=k.encode()+b'\0'+v.encode()
 return struct.pack('>I',len(d))+b'tEXt'+d+struct.pack('>I',zlib.crc32(b'tEXt'+d))
for p in Path('media').glob('*/*.png'):
 before=Image.open(p).tobytes()
 b=p.read_bytes();o=b[:8];i=8
 while i<len(b):
  n=12+int.from_bytes(b[i:i+4],'big');k=b[i+4:i+8]
  if k==b'IEND':o+=text('Copyright','2025-2026 Kartikey Verma, original work')+text('SPDX-License-Identifier','CC-BY-SA-4.0')
  if k not in (b'tEXt',b'iTXt',b'zTXt',b'eXIf'):o+=b[i:i+n]
  i+=n
 p.write_bytes(o)
 assert Image.open(p).tobytes()==before
