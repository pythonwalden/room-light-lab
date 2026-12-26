import fs from 'node:fs'
import {build} from 'esbuild'
fs.mkdirSync('dist',{recursive:true})
for(const name of ['index.html','app.js','style.css','mark.svg','frames','room.mesh'])
 fs.cpSync('web/'+name,'dist/'+name,{recursive:true})
fs.copyFileSync('model/studio.blend','dist/studio.blend')
fs.copyFileSync('node_modules/three/LICENSE','dist/three-LICENSE.txt')
fs.copyFileSync('node_modules/meshoptimizer/LICENSE.md','dist/meshoptimizer-LICENSE.txt')
await build({entryPoints:['scripts/viewer.js'],outfile:'dist/viewer.js',format:'esm',bundle:true,minify:true})
