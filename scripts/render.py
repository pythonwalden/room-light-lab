"""Render isolated linear passes from studio.blend. Run with Blender 4.5."""
import os,bpy as b
s=b.context.scene
D=b.data.objects
folder=os.path.abspath('temp')
os.makedirs(folder,exist_ok=True)
cam=[D['全屋 · 门侧'],D['左侧书写区 · 开关对照']]
def em(n):return next(k for k in D[n].active_material.node_tree.nodes if k.type=='EMISSION').inputs[1]
names=['唯一室外入光口','窗外渐变','吸顶灯出光面','挂灯出光面','一字灯扩散板','向上发光盘']
s.frame_set(116)
vs=[em(n) for n in names]
vals=[9000*.7/(3.14159265*300),2.5]+[v.default_value for v in vs[2:]]
prefs=b.context.preferences.addons['cycles'].preferences
if os.getenv("USE_OPTIX"):
 prefs.compute_device_type='OPTIX';prefs.get_devices()
 for dev in prefs.devices:dev.use=dev.type=='OPTIX'
 s.cycles.device='GPU'
else:s.cycles.device='CPU'
for n in names:D[n].active_material.node_tree.animation_data_clear()
s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_depth='32';s.render.image_settings.color_mode='RGB'
s.render.use_persistent_data=True
for ci in range(2):
 s.camera=cam[ci]
 for close in [1,0]:
  s.frame_set(85+16*close)
  for l in [4,2,3,5,0,6]:
   if l==6 and close==0:continue
   for j,v in enumerate(vs):v.default_value=vals[j] if j==l or (l==0 and j==1) else 0
   em('主屏').default_value=.62 if l==6 else 0
   s.cycles.samples=4 if l==6 else 12
   s.render.filepath=os.path.join(folder,f'b{ci}{close}{l}.exr')
   print('BASIS',ci,close,l,[round(v.default_value,2) for v in vs],flush=True)
   b.ops.render.render(write_still=True)

