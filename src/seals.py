import cadquery as cq,numpy as np,os

def save(name,shape):
 assert shape.val().isValid() and len(shape.solids().vals())==1
 v,f=shape.val().tessellate(.01,.14)
 v=np.array([q.toTuple() for q in v]); v,idx=np.unique(v.round(6),axis=0,return_inverse=True); f=idx[np.array(f)]
 np.savez('work/'+name+'.npz',v=v,f=f)
def box(x0,x1,y0,y1,h):return cq.Workplane('XY').moveTo((x0+x1)/2,(y0+y1)/2).rect(x1-x0,y1-y0).extrude(h)
def frame(n,t,h):
 outer=box(-17.55,17.55,-75.75,27.85,t).edges('|Z').fillet(1.45)
 if h is None:
  hole=box(-11.8,11.8,-73.78,26.02,t).edges('|Z').fillet(.8)
 else:
  # Symmetric reliefs keep both sides of the PCB edge clear.
  pts=[(-h,-73.55),(-4.6,-73.55),(-4.2,-72.05),(4.2,-72.05),(4.6,-73.55),(h,-73.55),(h,25.76 if h>9.4 else 25.38),(-h,25.76 if h>9.4 else 25.38)]
  hole=cq.Workplane('XY').polyline(pts).close().extrude(t).edges('|Z').fillet(.12 if h>9.4 else .42)
 shape=outer.cut(hole)
 for x in [-14.6,14.6]:
  for y in [-70,-40,-10,21]:shape=shape.cut(cq.Workplane('XY').moveTo(x,y).circle(1.8).extrude(t))
 save(n,shape)
frame('keeper',3,None)
def new(name,n,w):
 t=.6; h=w/2
 outer=box(-17.55,17.55,-75.75,27.85,t).edges('|Z').fillet(1.45)
 # PCB -7.025 to -5.425 runs to -72.8. relief reaches -73.55
 pts=[(-h,-71.88),(-8.05,-71.88),(-7.95,-73.55),(-4.50,-73.55),(-4.40,-71.88),(h,-71.88),(h,25.38),(-h,25.38)]
 hole=cq.Workplane("XY").polyline(pts).close().extrude(t)
 hole=hole.edges('|Z and >X').fillet(1.45)
 hole=hole.edges('|Z and <X').fillet(.28)
 from cadquery.selectors import BoxSelector
 hole=hole.edges(BoxSelector((-8.3,-74,.24),(-4.0,-71,.4))).fillet(.32)
 shape=outer.cut(hole)
 for x in [-14.6,14.6]:
  for y in [-70,-40,-10,21]:shape=shape.cut(cq.Workplane('XY').moveTo(x,y).circle(1.8).extrude(t))
 for j in range(n):shape=shape.cut(cq.Workplane('XY').moveTo(-17.95,-56+4*j).circle(1.55).extrude(t))
 save(name,shape)
 print(name,shape.val().Volume())
for i,w in enumerate([18.8,18.6,18.4]):new('seal'+str(i+1),i+1,w)
def ob(w,h,r,ht,z=0):
 return box(-w/2,w/2,-h/2,h/2,ht).edges('|Z').fillet(r).translate((0,0,z))
def rr(d,z):
 return ob(20+2*d,33+2*d,3.5+d,.5,z).faces('<Z').wires().val()
save('port7',ob(32,46,3,2.4).cut(ob(20,33,3.5,4,-1)))
for w,l in [(10,14),(12,16),(14,18)]:
 # outer face first, 2.4 wall under rim and 0.2 allowance, with 0.8 projection on barb
 s=ob(26,39,6.5,1.6)
 s=s.union(ob(19.6,32.6,3.3,3.2,1.4))
 lip=cq.Solid.makeLoft([rr(d,z) for d,z in [(-.2,4.2),(.8,4.5),(.8,4.9),(-.45,6.2)]],True)
 s=s.union(lip).cut(ob(16.2,29.2,1.8,7,.8))
 s=s.cut(cq.Workplane('XY',origin=(0,3,-1)).ellipse(w/2,l/2).extrude(10))
 # single transverse opening on forward short side
 s=s.cut(box(-.25,.25,4,21,8))
 save('plug'+str(w),s)
 print(w,s.val().Volume())
