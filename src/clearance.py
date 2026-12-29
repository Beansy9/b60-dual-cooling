import numpy as np, glob
from mathutils.bvhtree import BVHTree
def tree(p,offset=0):
 a=np.load(p);v,f=a['v'],a['f'];v[:,2]-=offset
 return BVHTree.FromPolygons(v.tolist(),f.tolist(),all_triangles=True),v[f]
from itertools import product
def cube(lo,hi):
 v=np.array(list(product(*zip(lo,hi))))
 f=[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]]
 return BVHTree.FromPolygons(v.tolist(),f)
for n in ['R710','R711','R7fit10','R7fit11','port7','plug10','plug12','plug14']:
 a=np.load('work/'+n+'.npz');v,f=a['v'],a['f'];s,tri=tree('work/'+n+'.npz')
 hits=[(i,j) for i,j in s.overlap(s) if i<j and not (set(f[i])&set(f[j]))]
 print(n,'self',len(hits));assert not hits
 if not n.startswith('R7'):continue
 for w in (10,12,14):
  q=np.load('work/plug%d.npz'%w);x,y,z=q['v'].T
  t=BVHTree.FromPolygons(np.array([x,53.65-z,55.5+y]).T.tolist(),q['f'].tolist(),all_triangles=True)
  assert not s.overlap(t),(n,w)
 # 16 x 21 x 24 surrogate. Turning box 32 x 32 centred at y8.5 z55.5
 for lo,hi in [((-8,8.5,45),(8,92,66)),((-8,-7.5,39.5),(8,24.5,71.5)),((-8,-2,-33),(8,19,55.5))]:
  b=cube(lo,hi)
  h=s.overlap(b);print('cable surrogate',len(h))
  if h:print(tri[h[0][0]])
  assert not h
 print(n,'pass')
for pitch in [80,81.28,86]:
 bv=[]
 for k,x in [('R710',0),('R711',pitch)]:
  a=np.load('work/'+k+'.npz');v,f=a['v'],a['f'];v[:,0]+=x
  bv.append(BVHTree.FromPolygons(v.tolist(),f.tolist(),all_triangles=True))
 assert not bv[0].overlap(bv[1]);print('ducts pass',pitch)
