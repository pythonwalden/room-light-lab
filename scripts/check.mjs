import fs from 'node:fs'
import assert from 'node:assert/strict'
for(let v=0;v<2;v++)for(let s=0;s<96;s++){
 const get=i=>fs.readFileSync('web/frames/'+v+'-'+String(21+i).padStart(3,'0')+'.jpg')
 const jpeg=get(s)
 assert.equal(jpeg.readUInt16BE(),0xffd8)
 assert.equal(jpeg.readUInt16BE(jpeg.length-2),0xffd9)
 for(const bit of [1,2,4,8])assert(!jpeg.equals(get(s^bit)))
}
console.log('192 images, 384 switch pairs OK')
