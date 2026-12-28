// SPDX-FileCopyrightText: 2025-2026 Kartikey Verma
// SPDX-License-Identifier: GPL-3.0-only
import React,{lazy,Suspense,useState} from 'react'
import {createRoot} from 'react-dom/client'
import {motion,useReducedMotion} from 'framer-motion'
import {marked} from 'marked'
import data from '../hardware/pcb/board.json'
import guide from '../docs/hardware.md?raw'
import safety from '../SAFETY.md?raw'
import setup from '../firmware/README.md?raw'
import contribute from '../CONTRIBUTING.md?raw'
import './style.css'
declare const __assets:string[]
const Viewer=lazy(()=>import('./Viewer'))
const parts:Record<string,{value:string,side:number,footprint:string,nets:Record<string,string>}>=data.parts
const fallback=<img alt="Oblique view of the reconstructed prototype" src="./media/renders/hero.png"/>
class Boundary extends React.Component<React.PropsWithChildren,{failed:boolean}>{
 state={failed:false}
 static getDerivedStateFromError(){return {failed:true}}
 render(){return this.state.failed?fallback:this.props.children}
}
const systems:Record<string,string>={U8:'Controller · design calls for N16R2, installed N16R8 reported',U1:'Single-cell charger',U2:'Protection controller · wiring under review',U3:'3.3 V regulator',Q2:'H1 low-side switch',Q3:'H2 low-side switch',Q4:'H3 low-side switch',Q5:'H4 low-side switch','MPU-1':'Six-axis inertial sensor',U5:'OV2640 flex connector',CARD1:'Storage · PSRAM conflict',USB1:'USB programming and power',M2:'Brushed motor mount',M1:'Brushed motor mount',M3:'Brushed motor mount',M4:'Brushed motor mount'}
const available=!!document.createElement('canvas').getContext('webgl2')
function App(){
 const reduced=useReducedMotion()
 const initial={view:'Orbit',rotate:!reduced,wire:false,clear:false,labels:false,isolate:false,explode:false,refName:'U8',reset:0}
 const [s,set]=useState(initial),[light,theme]=useState(false)
 const pick=(refName:string)=>set(v=>({...v,refName,rotate:false}))
 const p=parts[s.refName]
 const repo=import.meta.env.VITE_REPO_URL
 return <main className={light?'light':''}>
 <header className="flex items-center justify-between flex-wrap gap-4"><a href="#lab" className="brand">⌖　KV / Robotics</a><nav className="flex gap-5 items-center flex-wrap"><a href="#hardware">Hardware</a><a href="#docs">Guides</a><a href="#files">Files</a>{repo&&<a href={repo}>GitHub</a>}<button onClick={()=>theme(!light)}>{light?'Dark':'Light'}</button></nav></header>
 <section id="lab">
 <div className="stage">
 <motion.div className="title" initial={{opacity:reduced?1:0,y:reduced?0:14}} animate={{opacity:1,y:0}}>
 <small>V1.0　 /　 ESP32-S3　 /　 Experimental</small><h1>Silent<br/>Stalker</h1>
 <p>Engineered from scratch.<br/>Open by design.</p>
 <a href="#docs">Read the guides ↘</a>　<a href="#files">Files ↓</a>
 </motion.div>
 <div className="model"><Boundary><Suspense fallback={fallback}>{available?<Viewer s={s} pick={pick}/>:fallback}</Suspense></Boundary></div>
 </div>
 <div className="tools flex flex-wrap gap-2">
 {(['rotate','explode','wire','clear','labels','isolate'] as const).map((k,i)=><button key={k} aria-pressed={s[k]} onClick={()=>set({...s,[k]:!s[k]})}>{['Rotate',s.explode?'Assemble':'Explode','Wireframe','Transparent PCB','Labels','Isolate'][i]}</button>)}
 {['Top','Bottom'].map(view=><button key={view} onClick={()=>set({...s,view,rotate:false,reset:s.reset+1})}>{view}</button>)}
 <button onClick={()=>set({...initial,reset:s.reset+1})}>Reset</button></div>
 <div className="readout"><select aria-label="Inspect component" value={s.refName} onChange={e=>pick(e.target.value)}>{Object.keys(parts).sort().map(r=><option key={r}>{r}</option>)}</select>
 <div><strong>{p.value}</strong>　{systems[s.refName]||p.footprint} · {p.side===1?'Top':'Bottom'}<br/><small>{[...new Set(Object.values(p.nets).filter(n=>n.startsWith('GPIO')))].join(' ')||p.footprint}</small></div></div>
 <p className="hint">Drag to orbit · Scroll to zoom · Right-drag to pan · Bodies and propellers approximate</p>
 </section>
 <section id="hardware"><small>Electrical architecture</small><h2>Follow the board</h2>
 <p className="warn">Keep USB and battery disconnected. The protection circuit needs review. Flight validation is pending.</p>
 <div className="flex flex-wrap gap-2">{Object.entries(systems).slice(0,13).map(([r,text])=><a key={r} className="chip" href="#lab" onClick={()=>pick(r)}>{r} · {text.split(' ·')[0]}</a>)}</div>
 <article dangerouslySetInnerHTML={{__html:marked.parse(guide) as string}}/></section>
 <section id="docs"><h2>Development log</h2>
 <p>27 Oct 2025 · MINI CAM DRONE design. The author reports an assembled N16R8 prototype.</p><p>In review · Protection wiring, storage and ADC conflicts.</p><p>Planned · Corrected revision, bench measurements and flight validation.</p>
 <h2>Guides</h2>{[safety,setup,contribute].map((md,i)=><details key={i}><summary>{['Safety and assembly','Diagnostics and troubleshooting','Contributing'][i]}</summary><article dangerouslySetInnerHTML={{__html:marked.parse(md) as string}}/></details>)}</section>
 <section id="files"><h2>Project files</h2><p>{repo?'Repository linked above.':'Private preview · GitHub and Pages publication pending.'}</p>
 {__assets.map(a=><a className="download" key={a} download href={'./'+a}>{a}　↓</a>)}
 <footer>© 2025–2026 Kartikey Verma · Hardware CERN-OHL-S-2.0 · Code GPL-3.0-only · Media and documentation CC BY-SA 4.0</footer></section>
 </main>
}
createRoot(document.getElementById('root')!).render(<App/>)

