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
assets.push('media/diagrams/power.svg','hardware/gerbers/mini-cam-drone-2-reference.zip')
for(const line of fs.readFileSync('../hardware/SHA256SUMS','utf8').trim().split(/\r?\n/)){
 const file=line.split('  ')[1]
 if(!/^hardware\/(easyeda|bom|assembly|schematics)\/Cam-Drone-[\w.-]+$/.test(file))throw Error('Unexpected hardware path')
 assets.push(file)
}
for(const a of assets){
 fs.mkdirSync(path.join(directory,path.dirname(a)),{recursive:true})
 fs.copyFileSync('../'+a,path.join(directory,a))
}
export default defineConfig({base:'./',publicDir:directory,plugins:[react(),tailwind()],define:{__assets:JSON.stringify(assets)},build:{outDir:privateReview?'review-dist':'dist',license:true}})
