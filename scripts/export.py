"""Generate a low-overhead architectural cutaway. Vertex positions in 0.125 mm."""
import bpy as b, numpy as np, struct
s=b.context.scene
s.frame_set(106)
dep=b.context.evaluated_depsgraph_get()
xyz=[];rgb=[];idx=[];n=0
for o in s.objects:
    if o.type not in ('MESH','CURVE','SURFACE') or o.hide_render:continue
    if o.name in ('天花','左墙','窗外渐变','唯一室外入光口'):continue
    if any(c.name[:2] in ('07','11','20','25','31') for c in o.users_collection):continue
    if max(o.dimensions)<.025:continue
    obj=o.evaluated_get(dep)
    m=obj.to_mesh()
    if not m:continue
    m.calc_loop_triangles()
    a=np.empty((len(m.vertices),3),np.float32)
    m.vertices.foreach_get('co',a.ravel())
    mat=np.array(obj.matrix_world)
    a=a@mat[:3,:3].T+mat[:3,3]
    t=np.empty((len(m.loop_triangles),3),np.int32)
    m.loop_triangles.foreach_get('vertices',t.ravel())
    # Split shared vertices along paint boundaries for the web viewer.
    colors=None
    if len(m.materials)>1 and any(c.name.startswith('RKT ') for c in o.users_collection):
        pairs=np.column_stack((t.ravel(),np.repeat([f.material_index for f in m.loop_triangles],3)))
        unique, remap=np.unique(pairs,axis=0,return_inverse=True)
        a=a[unique[:,0]]
        t=remap.reshape(-1,3)
        colors=np.array([ma.diffuse_color[:3] for ma in m.materials])[unique[:,1]]
    obj.to_mesh_clear()
    if not len(t):continue
    if a[:,2].min()>2.48:continue
    if a[:,0].max()<.06 and a[:,2].max()>.2:continue
    col=np.array(o.active_material.diffuse_color[:3] if o.active_material else [.5]*3)
    if o.name=='主屏':col=[.13,.42,.66]
    if '地板' in o.name:col=[.38,.22,.13]
    xyz.append(np.round(a*8000).astype('<i2'))
    if colors is not None:
        rgb.append(np.round(255*np.clip(colors,0,1)**.5).astype('u1'))
    else:
        rgb.append(np.tile(np.round(255*np.clip(col,0,1)**.5).astype('u1'),(len(a),1)))
    idx.append(t+n);n+=len(a)
with open('web/room.bin','wb') as f:
    f.write(struct.pack('<I',n))
    np.vstack(xyz).tofile(f)
    np.vstack(rgb).tofile(f)
    f.write(bytes((-n)%4))
    np.vstack(idx).astype('<u4').tofile(f)
    print(n,f.tell())


