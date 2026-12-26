const $=id=>document.getElementById(id)
const params=new URLSearchParams(location.search)
const read=(key,max,fallback)=>params.has(key)&&/^\d+$/.test(params.get(key))&&+params.get(key)<=max?+params.get(key):fallback
let state=read('s',95,85),a=read('a',95,null),view=read('v',2,0),viewer
const lamps=[
 ['吸顶灯',3000,'M5 6h14M3 9h18v3Q12 17 3 12zM12 18v3M6 17l-2 2M18 17l2 2'],
 ['屏幕挂灯',200,'M3 6h18M8 9h8M2 10v8h20v-8M12 18v3M9 21h6'],
 ['长臂灯',520,'M2 21h9M6 21l-3-9 9-8 4 4M11 13l9-9 2 2-9 9z'],
 ['落地灯',1800,'M5 3h14q-1 6-7 6T5 3M12 9v12M7 21h10']
]
const bits=[8,4,2,1]
const file=s=>'frames/'+view+'-'+String(s+21).padStart(3,'0')+'.jpg'
const env=s=>['晴天','阴天','夜晚'][s>>5]+' · '+(s&16?'放下卷帘':'升起卷帘')
const detail=s=>lamps.filter((l,i)=>s&bits[i]).map(l=>l[0]).join(' + ')||'四灯全关'
const label=s=>env(s)+' · '+detail(s)
function select(id,v,fn){
 Array.from($(id).children).forEach((btn,i)=>{
  btn.setAttribute('aria-pressed',v===i)
  btn.onclick=()=>{fn(i);update()}
 })
}
lamps.forEach(([name,lm,path],i)=>{
 const btn=document.createElement('button')
 btn.setAttribute('role','switch')
 btn.innerHTML='<svg viewBox="0 0 24 24"><path d="'+path+'"/></svg><span>'+name+'<small>≈ '+lm+' lm</small></span><i></i>'
 btn.onclick=()=>{state^=bits[i];update()}
 $('lights').append(btn)
})
let sheetKey
function gallery(){
 const base=state&~15,key=view*100+base
 if(sheetKey!==key){
  $('gallery').replaceChildren()
  for(let mask=0;mask<16;mask++){
   const btn=document.createElement('button')
   btn.innerHTML='<img loading="lazy" alt="" src="'+file(base+mask)+'"><span>'+detail(mask)+'</span>'
   btn.onclick=()=>{state=base+mask;update();$('stage').scrollIntoView({block:'center'})}
   $('gallery').append(btn)
  }
  sheetKey=key
 }
 Array.from($('gallery').children).forEach((el,i)=>el.setAttribute('aria-pressed',i===(state&15)))
 $('scope').textContent=env(state)+' · 16 组'
}
function update(){
 const model=view===2,compare=a!==null&&!model
 history.replaceState(null,'','?v='+view+'&s='+state+(a===null?'':'&a='+a))
 select('views',view,i=>view=i)
 for(const id of ['panel','sheet','live','badge','download'])$(id).hidden=model
 for(const id of ['ref','badgeB','slide','split'])$(id).hidden=!compare
 $('space').hidden=$('model').hidden=!model
 $('compare').classList.toggle('active',compare)
 $('compare').textContent=model?'重置视角':compare?'退出对照':'⇆　开启对照'
 if(model){
  $('note').textContent='三维剖视 · 固定展示光'
  viewer??=import('./viewer.js').then(m=>m.mount($('model'))).catch(()=>{
    $('model').textContent='加载失败，请检查网络及 WebGL 2 支持后刷新。'
  })
  return
 }
 select('sky',state>>5,i=>state=(state&31)+32*i)
 select('blind',(state>>4)&1,i=>state=(state&~16)+16*i)
 Array.from($('lights').children).forEach((el,i)=>el.setAttribute('aria-checked',!!(bits[i]&state)))
 $('all').textContent=state&15?'全部关闭':'全部开启'
 $('live').src=$('download').href=file(state)
 $('live').alt=label(state)
 $('badge').textContent=compare?'A · 基准':env(state)
 if(compare){$('ref').src=file(a);$('ref').alt=label(a)}
 $('note').textContent=compare?'A　'+label(a)+'　 /　 B　'+label(state)+(a===state?'　切换任意条件开始对照。':''):'当前开启　'+detail(state)
 gallery()
}
$('slide').oninput=()=> $('stage').style.setProperty('--x',$('slide').value+'%')
$('all').onclick=()=>{state=state&15?state&~15:state|15;update()}
$('compare').onclick=async()=>{
 if(view===2){(await viewer)?.();return}
 a=a===null?state:null;update()
}
$('reset').onclick=()=>{state=85;a=null;update()}
$('share').onclick=async()=>{
 try{await navigator.clipboard.writeText(location.href);$('share').textContent='已复制';setTimeout(()=>$('share').textContent='复制链接',1600)}
 catch{prompt('复制当前场景链接',location.href)}
}
$('full').onclick=()=>document.fullscreenElement?document.exitFullscreen():$('stage').requestFullscreen?$('stage').requestFullscreen():window.open(view===2?'studio.blend':file(state))
update()
