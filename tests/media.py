# SPDX-FileCopyrightText: 2025-2026 Kartikey Verma
# SPDX-License-Identifier: GPL-3.0-only
from pathlib import Path
from PIL import Image
import subprocess,imageio_ffmpeg as ff
for p in Path('media/animations').iterdir():
 if p.suffix in ('.mp4','.gif','.webm'):
  subprocess.run([ff.get_ffmpeg_exe(),'-v','error','-xerror','-i',str(p),'-f','null','-'],check=True)
 else:Image.open(p).verify()
 print(p,flush=True)
