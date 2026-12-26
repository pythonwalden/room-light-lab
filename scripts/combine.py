import bpy as b,os,numpy as np,time
s=b.context.scene
p=os.path.abspath('temp')
dst=os.path.abspath('web/frames');os.makedirs(dst,exist_ok=True)
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96;s.render.image_settings.color_mode='RGB'
out=b.data.images.new('线性光照',1200,800,float_buffer=True,alpha=False)
def read(n):
 f=os.path.join(p,n+'.exr')
 for _ in range(240):
  if os.path.isfile(f) and os.path.getsize(f)>5000:break
  time.sleep(1)
 time.sleep(.35)
 im=b.data.images.load(f)
 assert tuple(im.size)==(1200,800),n
 a=np.empty(1200*800*4,dtype=np.float32);im.pixels.foreach_get(a);b.data.images.remove(im)
 print(n, np.mean(a[::4]),flush=True);return a
for ci in range(2):
 screen=read(f'b{ci}16')
 for close in (1,0):
  sky,*ls=[read(f'b{ci}{close}{j}') for j in [0,2,3,4,5]]
  for k,f in [(2,0),(1,1/3),(0,1)]:
   base=screen+sky*f
   for mask in range(16):
    pix=base.copy()
    for j,l in enumerate(ls):
     if mask&(8>>j):pix+=l
    pix[3::4]=1
    out.pixels.foreach_set(pix);out.update()
    out.save_render(os.path.join(dst,f'{ci}-{21+32*k+16*close+mask:03d}.jpg'),scene=s)
print('OK 192')
