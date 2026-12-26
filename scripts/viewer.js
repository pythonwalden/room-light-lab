import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {MeshoptDecoder as decoder} from 'meshoptimizer'
export async function mount(host){
 const res=await fetch('room.mesh')
 if(!res.ok) throw Error('Model unavailable')
 const file=await res.arrayBuffer()
 const [n,size,count]=new Uint32Array(file,0,3)
 await decoder.ready
 const data=new Uint8Array(n*12),index=new Uint32Array(count)
 decoder.decodeVertexBuffer(data,n,12,new Uint8Array(file,12,size))
 decoder.decodeIndexBuffer(new Uint8Array(index.buffer),count,4,new Uint8Array(file,12+size))
 const pos=new Float32Array(3*n),color=new Float32Array(n*3),shorts=new Int16Array(data.buffer)
 for(let i=0;i<n;i++)for(let j=0;j<3;j++){
  pos[i*3+j]=shorts[i*6+j]/8000
  color[i*3+j]=(data[i*12+6+j]/255)**2
 }
 const g=new T.BufferGeometry()
 g.setAttribute('position',new T.BufferAttribute(pos,3))
 g.setAttribute('color',new T.BufferAttribute(color,3))
 g.setIndex(new T.BufferAttribute(index,1))
 g.rotateX(-Math.PI/2)
 const scene=new T.Scene(),cam=new T.PerspectiveCamera(39,1.5,.03,30)
 const r=new T.WebGLRenderer({antialias:true})
 r.setClearColor(0xe7e4db)
 r.setPixelRatio(Math.min(1.5,devicePixelRatio))
 const model=new T.Mesh(g,new T.MeshStandardMaterial({vertexColors:true,flatShading:true,side:T.DoubleSide}))
 model.castShadow=model.receiveShadow=true
 const sun=new T.DirectionalLight(0xfff2da,2.1)
 sun.position.set(-3,7,-1)
 sun.target.position.set(1,0,-1.7)
 r.shadowMap.enabled=sun.castShadow=true
 sun.shadow.mapSize.set(2048,2048)
 sun.shadow.normalBias=.008
 r.shadowMap.autoUpdate=false
 r.shadowMap.needsUpdate=true
 scene.add(model,sun,sun.target,new T.HemisphereLight(0xfffaff,0xead6c3,1.7))
 host.replaceChildren(r.domElement)
 const orbit=new OrbitControls(cam,r.domElement)
 cam.position.set(-4.1,4.9,-.55)
 orbit.target.set(1.3,1,-1.7)
 orbit.maxPolarAngle=1.53
 orbit.minDistance=.45
 orbit.maxDistance=10
 orbit.update()
 orbit.saveState()
 const draw=()=>r.render(scene,cam)
 orbit.addEventListener('change',draw)
 new ResizeObserver(()=>{
  if(!host.clientWidth)return
  r.setSize(host.clientWidth,host.clientHeight)
  cam.aspect=host.clientWidth/host.clientHeight
  cam.updateProjectionMatrix()
  draw()
 }).observe(host)
 return ()=>orbit.reset()
}

