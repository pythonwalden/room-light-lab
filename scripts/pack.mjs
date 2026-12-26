import fs from 'node:fs'
import {MeshoptEncoder as encoder} from 'meshoptimizer'
await encoder.ready
const raw=fs.readFileSync('web/room.bin'), n=raw.readUInt32LE()
const vertices=new Uint8Array(n*12)
for(let i=0;i<n;i++){
 vertices.set(raw.subarray(4+i*6,10+i*6),i*12)
 vertices.set(raw.subarray(4+6*n+i*3,7+6*n+i*3),i*12+6)
}
const idx=raw.subarray(4+Math.ceil(n*9/4)*4)
const v=encoder.encodeVertexBuffer(vertices,n,12)
const t=encoder.encodeIndexBuffer(idx,idx.length/4,4)
fs.writeFileSync('web/room.mesh',Buffer.concat([new Uint8Array(new Uint32Array([n,v.length,idx.length/4]).buffer),v,t]))
console.log(n,v.length,t.length)
