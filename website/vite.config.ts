// SPDX-FileCopyrightText: 2025-2026 Kartikey Verma
// SPDX-License-Identifier: GPL-3.0-only
import {defineConfig} from 'vite'
import react from '@vitejs/plugin-react'
import tailwind from '@tailwindcss/vite'
import fs from 'node:fs'
import path from 'node:path'
const privateReview=process.env.PRIVATE_REVIEW==='1'
const directory=privateReview?'review-assets':'public'
const assets=['models/gltf/stalker.glb','media/renders/hero.png','hardware/pcb/board.json','docs/npm-notices.txt','docs/fiber-license.txt','docs/dependencies.md','LICENSE.md','THIRD_PARTY_NOTICES.md','SAFETY.md','docs/hardware.md','CONTRIBUTING.md','firmware/README.md',...fs.readdirSync('../LICENSES').map(n=>'LICENSES/'+n)]
if(privateReview) for(const dir of ['schematics','bom','assembly','easyeda']){
 for(const n of fs.readdirSync('../hardware/'+dir)) if(n.startsWith('Cam-Drone'))assets.push('hardware/'+dir+'/'+n)
}
for(const a of assets){
 fs.mkdirSync(path.join(directory,path.dirname(a)),{recursive:true})
 fs.copyFileSync('../'+a,path.join(directory,a))
}
export default defineConfig({base:'./',publicDir:directory,plugins:[react(),tailwind()],define:{__assets:JSON.stringify(assets)},build:{outDir:privateReview?'review-dist':'dist',license:true}})

