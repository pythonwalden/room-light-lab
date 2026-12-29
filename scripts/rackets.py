"""Run from project root on the public studio. Dimensions in metres, decorative approximations."""
import bpy as b, os
from math import pi,sin,cos,sqrt
from mathutils import Vector
D=b.data
s=b.context.scene
s.frame_set(116)
rack=next(c for c in D.collections if c.name.startswith('15 '))
for o in list(rack.objects):
    if o.name.split('.')[0] in ('碳纤维拍框','竖线','横线','手胶纹','拍杆','手胶','球拍挂钩'):
        D.objects.remove(o,do_unlink=True)
for c in list(D.collections):
    if c.name.startswith('RKT '):
        for o in list(c.objects):D.objects.remove(o,do_unlink=True)
        D.collections.remove(c)
def mat(hexcode,metal=.36,rough=.27):
    m=D.materials.new('Finish '+hexcode)
    m.diffuse_color=[(a/255)**2.2 for a in bytes.fromhex(hexcode)]+[1]
    m.use_nodes=True
    p=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    for k,v in [('Base Color',m.diffuse_color),('Metallic',metal),('Roughness',rough)]:p.inputs[k].default_value=v
    return m
black=mat('151a24');white=mat('f5efe0',0,.55);steel=mat('a5adb8',.75);cord=mat('f6eee0',0,.43)
def obj(name,data):
    o=D.objects.new(name,data);col.objects.link(o)
    o.location=origin
    return o
def mesh(name,vs,fs,ms,ids):
    m=D.meshes.new(name);m.from_pydata(vs,[],fs);m.update()
    for ma in ms:m.materials.append(ma)
    for p,i in zip(m.polygons,ids):p.material_index=i;p.use_smooth=True
    return obj(name,m)
def paths(name,lines,r,ma):
    c=D.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=1;c.use_fill_caps=True
    for line in lines:
        sp=c.splines.new('POLY');sp.points.add(len(line)-1)
        for p,q in zip(sp.points,line):p.co=(*q,1)
    c.materials.append(ma)
    return obj(name,c)
def lathe(name,profile,ms,N=32):
    vs=[];fs=[];ids=[]
    for k,(z,r,i) in enumerate(profile):
        for j in range(N):
            t=j*2*pi/N
            vs.append((r*cos(t),r*sin(t),z))
            if k:
                a=(k-1)*N+j;d=(k-1)*N+(j+1)%N
                fs.append((a,d,d+N,a+N));ids.append(i)
    return mesh(name,vs,fs,ms,ids)
specs=[
 ('HALBERTEC 8000','07b7d2','ff3887','172033',.091,.123,.86,.00345),
 ('ASTROX 77 PRO','252631','ff6715','e9c29a',.092,.123,.83,.0034),
 ('BRAVE SWORD 12L','f1f5fa','338ad9','113574',.094,.124,.89,.0035),
 ('BONNY MOTA','522582','bc7bfa','ebcc83',.091,.122,.84,.00325),
 ('ASTROX 100 ZZ','102656','ff6528','268bef',.089,.120,.82,.00315)]
for i,(name,base,accent,trim,w,h,power,r) in enumerate(specs):
    col=D.collections.new('RKT '+str(i+1)+' '+name);s.collection.children.link(col)
    origin=Vector((1.19+i*.04,3.268,.27))
    A,B,C=map(mat,(base,accent,trim))
    grip=[white,black,white,black,white][i]
    z0=.6705-h
    def signed(x):return abs(x)**power*(1 if x>0 else -1)
    def rim(t):
        return w*signed(sin(t))*(1+.061*cos(t)),z0+h*signed(cos(t))
    vs=[];fs=[];ids=[];N=288;M=12
    for j in range(N):
        t=2*pi*j/N;y,z=rim(t)
        a,bz=rim(t-.001);c,d=rim(t+.001)
        normal=Vector((bz-d,c-a)).normalized()
        sector=min(j,N-j)
        paint=1 if (i==0 and j<144) or (i and (18+i*3<sector<45+i*4 or 96-i*3<sector<107)) else 0
        if sector in [13,15,16,112,113,118,119,120,121]:paint=2
        for k in range(M):
            u=2*pi*k/M
            thick=.0045*(1-.12*abs(sin(2*u)) if i==2 else 1)
            vs.append((.0057*cos(u),y+normal.x*thick*sin(u),z+normal.y*thick*sin(u)))
            ix=j*M+k;nx=((j+1)%N)*M+k
            delta=1 if k<M-1 else 1-M
            fs.append((ix,nx,nx+delta,ix+delta))
            ids.append(3 if k in (8,9) else (2 if k==1 and sector<80 else paint))
    mesh('Isometric hoop',vs,fs,[A,B,C,black],ids)
    # Intersections with the sampled contour, including the wider top shoulders.
    lines=[];eyes=[]
    for axis,count,step in [(0,22,.00765),(1,21,.00965)]:
        for j in range(count):
            v=(j-(count-1)/2)*step+(z0 if axis else 0)
            ends=[]
            for k in range(N):
                a=rim(2*pi*k/N);q=rim(2*pi*(k+1)/N)
                if min(a[axis],q[axis])<=v<max(a[axis],q[axis]):
                    f=(v-a[axis])/(q[axis]-a[axis])
                    end=Vector((0,a[0]+f*(q[0]-a[0]),a[1]+f*(q[1]-a[1])))
                    ends.append(end)
                    dr=(end-Vector((0,0,z0))).normalized()
                    eyes.append([end-.0055*dr,end+.0048*dr])
            assert len(ends)==2
            lines.append([x+Vector((.00034*(-1)**axis,0,0)) for x in ends])
    paths('String bed 22 x 21',lines,.000335,cord)
    paths('Grommets',eyes,.00117,black)
    joint=z0-h
    lathe('Shaft and T',[(.17,r,0),(.193,r,0),(.196,r,1),(.198,r,2),(.20,r,1),(.225,r,0),(.23,r,1),(.231,r,2),(.233,r,1),(.34,r,0),(.35,r,1),(.38,r,2),(joint-.024,r,0),(joint-.012,.004,1),(joint-.003,.0065,0),(joint+.002,.004,0)],[A,B,C])
    lathe('Flared cone',[(.15,.0122,0),(.161,.012,0),(.163,.012,1),(.164,.0117,2),(.17,.009,0),(.178,.0047,0),(.18,.0043,1),(.182,r,2)],[A,B,C])
    lathe('Grip',[(0,0,0),(0,.0138,0),(.004,.014,0),(.006,.014,1),(.016,.0124,2),(.148,.0122,2),(.149,.0126,0),(.157,.0126,0),(.158,.012,1)],[black,B,grip],16)
    paths('Spiral overlap',[[((.0123+.0016*max(0,1-j/28))*cos(j*pi/20),(.0123+.0016*max(0,1-j/28))*sin(j*pi/20),.006+.142*j/440) for j in range(441)]],.00052,grip)
    for side in [1,-1]:
        t=D.curves.new('Shaft lettering','FONT');t.body=name;t.size=.004;t.space_character=1.25;t.align_x='CENTER';t.align_y='CENTER'
        t.materials.append(black if i==2 else white)
        label=obj('Model name',t);label.location+=Vector((side*r,0,.28))
        label.rotation_euler=(0,side*pi/2,0)
    # Thin metal support passes through the upper gap under the rim.
    paths('Peg', [[(-.011,.112,.666),(-.011,0,.666),(-.009,0,.662),(.009,0,.662),(.011,0,.668),(.011,0,.68)]],.0028,steel)
D.orphans_purge(do_recursive=True)
b.context.preferences.filepaths.file_preview_type='NONE'
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('model/studio.blend'),compress=True)

