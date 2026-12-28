// SPDX-FileCopyrightText: 2025-2026 Kartikey Verma
// SPDX-License-Identifier: GPL-3.0-only
import {Canvas,useFrame,useThree} from '@react-three/fiber'
import {OrbitControls,Html,useGLTF} from '@react-three/drei'
import {useEffect,useRef} from 'react'
import * as T from 'three'
import type {OrbitControls as Controls} from 'three-stdlib'
export type Settings={view:string,explode:boolean,labels:boolean,wire:boolean,clear:boolean,isolate:boolean,rotate:boolean,refName:string,reset:number}
type Props={s:Settings,pick:(id:string)=>void}
function Model({s,pick}:Props){
 const {scene}=useGLTF('./models/gltf/stalker.glb')
 const controls=useRef<Controls>(null)
 const {camera,size}=useThree()
 const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches
 useEffect(()=>{
  const c=controls.current!
  c.target.set(0,0,0)
  const top=s.view==='Top',bottom=s.view==='Bottom'
  camera.position.set(top||bottom?0:85,top?220:bottom?-220:124,top||bottom?.01:179)
  const ortho=camera as T.OrthographicCamera
  ortho.zoom=Math.min(size.width/189,size.height/147);ortho.updateProjectionMatrix()
  c.update()
 },[camera,size,s.view,s.reset])
 useEffect(()=>{
  scene.children.forEach(o=>{
   const r=o.name
   o.userData.base??=o.position.y
   o.visible=!s.isolate||r===s.refName
   o.userData.lift=s.explode?(r==='U8'?36:/^M\d$/.test(r)?23:o.userData.base>0?12:o.userData.base<0?-18:0):0
   o.traverse(m=>{
    if(!(m instanceof T.Mesh))return
    if(!m.userData.unique){m.material=m.material.clone();m.userData.unique=true}
    m.material.wireframe=s.wire
    m.material.transparent=s.clear&&r==='PCB'
    m.material.opacity=m.material.transparent?.21:1
    m.material.depthWrite=!m.material.transparent
    m.material.emissive?.set(r===s.refName?0x073546:0)
   })
  })
 },[s,scene])
 useFrame(({pointer},dt)=>{
  for(const o of scene.children)o.position.y=T.MathUtils.damp(o.position.y,o.userData.base+o.userData.lift,reduced?1000:8,dt)
  scene.rotation.z=reduced||!s.rotate?0:pointer.x*.028
 })
 return <>
 <ambientLight intensity={1.35}/><hemisphereLight args={['#eefaff','#93b1c7',1.6]}/>
 <directionalLight position={[40,120,60]} intensity={3}/><directionalLight position={[-50,-80,30]} intensity={2.5}/>
 <primitive object={scene} onClick={(e:any)=>{if(e.delta>4)return;let o=e.object;while(o.parent&&o.parent!==scene)o=o.parent;if(o.userData.ref)pick(o.userData.ref)}}/>
 {s.labels&&['U8','Q2','USB1','MPU-1','M2','U5'].map(r=>{
 const o=scene.getObjectByName(r)!
 return <Hot key={r} o={o} pick={pick}/>
 })}
 <OrbitControls ref={controls} makeDefault enableDamping={!reduced} autoRotate={s.rotate} autoRotateSpeed={.65} minZoom={.7} maxZoom={65}/>
 </>
}
function Hot({o,pick}:{o:T.Object3D,pick:Props['pick']}){
 const group=useRef<T.Group>(null)
 useFrame(()=>o.getWorldPosition(group.current!.position))
 return <group ref={group}><Html center zIndexRange={[4,1]}><button onClick={()=>pick(o.name)}>{o.name}</button></Html></group>
}
export default function Viewer(props:Props){
 return <Canvas orthographic camera={{near:.1,far:1500,position:[85,124,179],zoom:3}} dpr={[1,1.45]}><Model {...props}/></Canvas>
}
