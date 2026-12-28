# Rebuilding the preview

Use Python 3.13 and the packages in requirements.txt. Run commands from the repository root unless indicated otherwise.

1. For a private source audit only, put the exact originals at the paths in hardware/SHA256SUMS and verify hashes before running python scripts/extract.py. Review the resulting diff. This reads the MINI CAM DRONE native stream, workbook and drawings. It does not certify DRC.
2. Run python scripts/surface.py and blender -b -P scripts/studio.py with Blender 5.3.1 and the bundled studio world. Wait for all 13 views. The Blender file contains the hero scene. The GLB uses numeric mm coordinates for the custom viewer. Apply a scale of 0.001 in metre-based importers.
3. On Windows with Arial Bold installed, run python scripts/films.py, python scripts/banner.py and python scripts/metadata.py. The films use ModernGL and FFmpeg. Large motion assets are for private release packaging. The animations omit sound. Test with python tests/media.py.
4. With Node 24 installed, enter website and run npm ci then npm run build. The ordinary build omits local originals. In PowerShell set $env:PRIVATE_REVIEW='1' only for the private build, then run npm run build. Serve review-dist on loopback only. Never deploy review-dist or review-assets. Do not commit either folder. Unset the variable afterwards. The optional VITE_REPO_URL must identify a real approved repository.
5. From the root, run python tests/browser.py with Chrome installed after the private build. It creates review screenshots in .work. Run python scripts/notices.py after dependency changes and review generated evidence before committing.
