import bpy,bmesh,math,numpy as np
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
def meshobj(v,f):
 m=bpy.data.meshes.new("m");m.from_pydata(v,[],f);m.update()
 obj=bpy.data.objects.new("s",m);bpy.context.collection.objects.link(obj);return obj
def boolop(obj,cutter,mode):
 mod=obj.modifiers.new("bool",'BOOLEAN');mod.object=cutter;mod.operation=mode;mod.solver='EXACT'
 bpy.context.view_layer.objects.active=obj
 bpy.ops.object.modifier_apply(modifier=mod.name)
 bpy.data.objects.remove(cutter,do_unlink=True)
def prism(P,y0,y1):
 # XZ CCW
 n=len(P);return meshobj([(x,y,z) for y in (y0,y1) for x,z in P],[list(range(n)),list(range(n,2*n))[::-1]]+[[i,i+n,(i+1)%n+n,(i+1)%n] for i in range(n)])
def rect(obj,x1,x2,y1,y2,z1,z2,mode='UNION'):
 boolop(obj,prism([(x1,z1),(x2,z1),(x2,z2),(x1,z2)],y1,y2),mode)
def clean(obj,step):
 m=obj.data;b=bmesh.new();b.from_mesh(m);b.verts.ensure_lookup_table()
 bmesh.ops.remove_doubles(b,verts=list(b.verts),dist=0.000025)
 bmesh.ops.dissolve_limit(b,angle_limit=0.00008,verts=list(b.verts),edges=list(b.edges),delimit=set())
 bmesh.ops.triangulate(b,faces=list(b.faces))
 bmesh.ops.remove_doubles(b,verts=list(b.verts),dist=0.004 if step in ["final","sample"] else .00004)
 bmesh.ops.recalc_face_normals(b,faces=list(b.faces))
 nbad=sum(not e.is_manifold for e in b.edges)
 print(step,'bad',nbad,'V',len(b.verts),'vol',round(b.calc_volume(signed=True),3),'minarea',min(f.calc_area() for f in b.faces),flush=True)
 b.to_mesh(m);b.free();m.update()
def write(obj,file):
 m=obj.data;np.savez('work/'+file+'.npz',v=np.array([list(q.co) for q in m.vertices]),f=np.array([list(q.vertices) for q in m.polygons]))
def rounded(w,h,r,z0):
 p=[]
 for a,dx,dz in [(0,1,1),(90,-1,1),(180,-1,-1),(270,1,-1)]:
  for t in np.linspace(a,a+90,13):
   p.append(((w/2-r)*dx+r*math.cos(math.radians(t)),z0+(h/2-r)*dz+r*math.sin(math.radians(t))))
 return p
for n in (10,11):
 a=np.load('work/B%d.npz'%n);o=meshobj(a['v'].tolist(),a['f'].tolist())
 # reinstate the top of the sleeve and the entire glass-side wall. Remove six blind lid holes.
 rect(o,-8,8,25.9,27.9,0,11)
 rect(o,-13.35,13.35,25.9,52,10,25.5)
 rect(o,-13.35,13.35,43.5,52,22,74)
 rect(o,-8,8,32,46,20,37)
 # Open rear chamber, shoulder, and connector feed. Keep clear of collar screw pilots.
 rect(o,-10.0,10.0,15.5,46,39,72,'DIFFERENCE')
 rect(o,-8.8,8.8,0.25,46,25.5,41,'DIFFERENCE')
 rect(o,-12.2,12.2,39,49.6,35,74.6,'DIFFERENCE')
 rect(o,-9,9,36,49.6,25.5,36,'DIFFERENCE')
 boolop(o,prism(rounded(20,33,3.5,55.5),48,54),'DIFFERENCE')
 clean(o,'final');write(o,'R7%d'%n)
 rect(o,-102,80,-90,100,-3,80,'INTERSECT');clean(o,'sample');write(o,'R7fit%d'%n)
 bpy.data.objects.remove(o,do_unlink=True)
