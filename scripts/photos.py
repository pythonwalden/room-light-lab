"""Render the installed rack, then a temporary tabletop arrangement. Never saves the scene."""
import os,bpy as b
from mathutils import Vector
from math import pi
s=b.context.scene
s.frame_set(116)
s.render.engine='CYCLES'
prefs=b.context.preferences.addons['cycles'].preferences
if os.getenv('USE_OPTIX'):
    prefs.compute_device_type='OPTIX';prefs.get_devices()
    for d in prefs.devices:d.use=d.type=='OPTIX'
    s.cycles.device='GPU'
else:s.cycles.device='CPU'
s.cycles.samples=int(os.getenv('SPP','24'));s.cycles.use_denoising=True
s.render.resolution_percentage=int(os.getenv('SCALE','100'))
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=98
s.render.use_border=False
s.render.use_stamp=False
s.camera=b.data.objects.new('Photo',b.data.cameras.new('Photo'))
s.collection.objects.link(s.camera)
cam=s.camera;cam.data.clip_start=.01
def shot(file,eye,target,lens,w=2100,h=1400):
    cam.location=eye;cam.rotation_euler=(Vector(target)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
    cam.data.lens=lens
    s.render.resolution_x=w;s.render.resolution_y=h
    s.render.filepath=os.path.abspath('docs/'+file+'.jpg')
    b.ops.render.render(write_still=True)
next(c for c in b.data.collections if c.name.startswith('04 ')).hide_render=True
shot('rack',(1.94,2.42,.91),(1.33,3.28,.647),34)
shot('detail',(1.65,2.93,.94),(1.28,3.23,.839),62)
cols=sorted((c for c in b.data.collections if c.name.startswith('RKT ')),key=lambda c:c.name)
for o in list(s.objects):
    if o!=cam and not any(c in cols for c in o.users_collection):b.data.objects.remove(o,do_unlink=True)
for i,c in enumerate(cols):
    for o in c.objects:
        if o.name.startswith('Peg'):continue
        o.hide_render=False
        o.location+=Vector((.04,-3.268+.221*(i-2),-.27))
        o.location.x-=1.19+i*.04
b.ops.mesh.primitive_cube_add(location=(0,0,.34))
plane=b.context.object;plane.scale=(.008,4,4)
m=b.data.materials.new('Slate');m.diffuse_color=(.032,.057,.075,1);plane.data.materials.append(m)
for location,energy,size,color in [((.74,-.63,1.1),14,.65,(1,.92,.81)),((.43,.84,.46),8,.52,(.69,.83,1))]:
    b.ops.object.light_add(type='AREA',location=location)
    l=b.context.object;l.data.energy=energy;l.data.size=size;l.data.color=color
    l.rotation_euler=(Vector((0,0,.33))-l.location).to_track_quat('-Z','Y').to_euler()
s.view_settings.exposure=.65
shot('lineup',(2.24,0,.336),(0,0,.336),66,2580,1620)
shot('grips',(.435,-.342,.36),(.04,-.108,.172),51)
shot('strings',(.385,.63,.72),(.04,.34,.55),53)


