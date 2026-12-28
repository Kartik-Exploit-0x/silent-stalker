# Third-party notices and distribution review

The project notices cover Kartikey Verma’s original work only. Third-party terms survive unchanged. Keep this file and applicable upstream texts with redistributed materials.

## Hardware and media

The EasyEDA archive contains 37 footprint documents, 54 symbol documents and 54 device documents. All 77 placements reference model titles, 25 distinct titles. See [placement inventory](hardware/pcb/board.json) for model names, nets and footprint associations. No vendor STEP mesh is embedded as a standalone file. EasyEDA library redistribution rights, embedded image provenance, supplier fields, PDF artwork and procurement data are unconfirmed. The author supplied the four engineering files for publication. They retain upstream metadata and library references. The project grants apply only to original contributions. Verify third-party permissions before reusing embedded assets. References to Espressif, TDK InvenSense, OmniVision and other vendors identify parts only.

The Blender geometry and materials are procedural approximations. The packed studio.exr is from Blender 5.3’s CC0 studio lights, credited to Greg Zaal, [Poly Haven](https://polyhaven.com/). Blender identifies the probable original as studio_small_01. No external lens model, music, photographs or footage is included. The web UI requests system fonts. The film generator uses locally installed Arial Bold. No font binary is shipped separately. Blender lettering is converted to mesh. Review any embedded font or image in original PDFs before release.

## Software

[Locked npm inventory](docs/dependencies.md) records direct, transitive and platform-specific packages. [Collected notices](docs/npm-notices.txt) preserve installed license files. webgl-constants 1.1.1 has an MIT file crediting Tim van Scherpenzeel despite missing manifest metadata. MIT, ISC, BSD-3-Clause, Apache-2.0 and 0BSD dependencies generally permit GPLv3 distribution with applicable notices retained. Build tools include MPL-2.0 Lightning CSS and BlueOak-1.0.0 graceful-fs. Do not relicense their files. No toolchain is vendored. Check Vite’s generated bundle license inventory, optional builds and all manifest-only packages before distribution, especially React Three Fiber and maath. A declared identifier alone does not supply a copyright notice.

The installed Espressif Arduino framework 3.20017.241212+sha.dcc1105b and Wire declare LGPL-2.1-or-later. Source-only integration is intended. Preserve library licensing and provide corresponding source, relinking materials and applicable installation information before shipping linked firmware. ESP-IDF components, ROM interfaces, prebuilt archives, radio libraries and toolchain exceptions require artifact-level review. No compiled firmware is included in release packaging.

Local tools include Blender (GPL), Python, PyMuPDF (AGPL or commercial), openpyxl (MIT), Shapely (BSD), Pillow (HPND), NumPy (BSD), ModernGL (MIT), Playwright (Apache-2.0), imageio-ffmpeg (BSD) and a separately installed FFmpeg build. No tool binaries are shipped. The private extraction helper imports PyMuPDF. Review AGPL interaction before distributing a combined tool or offering it as a service. See [GNU compatibility guidance](https://www.gnu.org/licenses/gpl-faq.html) and [Creative Commons compatibility](https://creativecommons.org/share-your-work/licensing-considerations/compatible-licenses/).

## Redistribution review

Keep code, hardware sources and creative works separately identifiable. The three licenses coexist for independent works. No blanket compatibility finding is made for inseparable derivatives. Resolve source availability, third-party grants, asset provenance, privacy and dependency notices before distribution.

## Bundle review

Vite identified 17 MIT packages in the local production bundle. It emitted no text for React Three Fiber, so retain the separate [Poimandres license](docs/fiber-license.txt) fetched from the [upstream repository](https://github.com/pmndrs/react-three-fiber/blob/master/LICENSE). Verify this against the exact release tag before redistribution. The full installation inventory includes build-only and optional dependencies outside the bundle.
