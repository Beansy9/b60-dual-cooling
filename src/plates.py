import numpy as np, xml.etree.ElementTree as E,zipfile,uuid,os,lib3mf,collections,scipy.sparse as sp
from scipy.sparse.csgraph import connected_components
from pathlib import Path
def load(n):
 t=np.load('work/'+n+'.npz');v,f=t['v'],t['f']
 if n in ('R710','R711','R7fit10','R7fit11'):v[:,2]*=-1;f=f[:,::-1]
 return v,f
def stl(file,tris):
 tri=np.asarray(tris,np.float32)
 a=np.zeros(len(tri),dtype=[('normal','3f4'),('v','(3,3)f4'),('att','u2')])
 a['v']=tri;c=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);assert np.min(np.linalg.norm(c,axis=1))>0
 a['normal']=c/np.linalg.norm(c,axis=1)[:,None]
 open(file,'wb').write(b'B60 R7 | geometry only | mm'.ljust(80)+len(a).to_bytes(4,'little')+a.tobytes())
def check(v,f):
 assert len(v)==len(np.unique(v,axis=0))
 e=np.vstack([f[:,[i,(i+1)%3]] for i in range(3)])
 edges=set(map(tuple,e));assert len(edges)==len(e) and all((b,a) in edges for a,b in edges)
 assert connected_components(sp.csr_matrix((np.ones(len(e)),e.T),shape=(len(v),len(v))),directed=False)[0]==1
 tri=v[f];vol=np.sum(np.cross(tri[:,1],tri[:,2])*tri[:,0])/6;assert vol>0
 return vol
plates={'ASA':[
 ('01_Port_gauge',[('port7',128,128)]),
 ('02_Upper_duct',[('R710',128,128)]),
 ('03_Lower_duct',[('R711',128,128)]),
 ('04_Retainers_pair',[('keeper',93,128),('keeper',163,128)]),
 ('05_S_spacer_print_twice',[('R5_18',128,128)]),
 ('06_A_insert_print_twice',[('R5_20',128,128)]),
 ('07_Board_rail',[('R5_12',128,128)]),
 ('08_Glass_rail',[('R5_13',128,128)]),
 ('09_Pump_bars_85',[('R5_14',99,128),('R5_15',157,128)]),
 ('10_Compact_legs',[('R5_16',128,68),('R5_17',128,188)]),
 ('11_Unpowered_upper_fit',[('R7fit10',128,128)]),
 ('12_Unpowered_lower_fit',[('R7fit11',128,128)])],
 'TPU':[('01_Plugs_trial',[('plug10',82,128),('plug12',128,128),('plug14',174,128)]),
 ('02_Gaskets_trial',[('seal1',70,128),('seal2',128,128),('seal3',186,128)])]}
names=dict(port7='Port fit gauge',R710='R7 upper integral cable bay',R711='R7 lower integral cable bay',keeper='Perimeter retainer',plug10='10x14',plug12='12x16',plug14='14x18',seal1='Gasket 18.8',seal2='Gasket 18.6',seal3='Gasket 18.4',R7fit10='Unpowered check upper',R7fit11='Unpowered check lower',R5_12='Board rail',R5_13='Glass rail',R5_14='Rear bar',R5_15='Front bar',R5_16='Leg one',R5_17='Leg two',R5_18='S spacer print twice',R5_20='Open insert print twice')
def xml(a):return E.tostring(a,encoding='utf-8',xml_declaration=True)
def meta(a,**fields):
 for k,v in fields.items():E.SubElement(a,'metadata',key=k,value=str(v))
def shift(x,y,h):return '1 0 0 0 1 0 0 0 1 %g %g %g'%(x,y,h)
def uid(n):return str(uuid.uuid5(uuid.NAMESPACE_URL,'b60r7/'+str(n)))
log=[]
for material,group in plates.items():
 name='print/B60_R7_'+material+'.3mf'
 root=E.Element('model',{'unit':'millimeter','xml:lang':'en-US','xmlns':'http://schemas.microsoft.com/3dmanufacturing/core/2015/02','xmlns:BambuStudio':'http://schemas.bambulab.com/package/2021'})
 for k,val in [('Application','BambuStudio-02.09.02.65'),('BambuStudio:3mfVersion','1'),('Title','B60 R7 '+material),('Description','Prototype | geometry only. Select X1C and appropriate '+material+' filament. Read the project guide first. Not sliced.')]:
  E.SubElement(root,'metadata',name=k).text=val
 # No vendor-generated slice data
 root.find('metadata').text='B60 R7 CAD export'
 res=E.SubElement(root,'resources'); build=E.SubElement(root,'build')
 cfg=E.Element('config');pl=[];counter=0
 for pi,(title,parts) in enumerate(group):
  plate=E.Element('plate');pl.append(plate);meta(plate,plater_id=pi+1,plater_name=material+' '+title,locked='false',filament_map_mode='Auto For Flush')
  triangles=[];rects=[]
  for n,x,y in parts:
   counter+=1; a=2*counter-1;b=a+1
   v,f=load(n)
   size=np.ptp(v,0);v=v-(v.min(0)+v.max(0))/2
   t=[x,y,size[2]/2];globalshift=[307.2*(pi%3 if material=="TPU" else pi%4),-307.2*(pi//4),0];world=v+t
   lo,hi=world.min(0),world.max(0)
   assert np.all(lo[:2]>10) and np.all(hi[:2]<246) and hi[2]<245 and abs(lo[2])<1e-5
   assert all(np.any((lo[:2]-hi2[:2])>5.9) or np.any((lo2[:2]-hi[:2])>5.9) for lo2,hi2 in rects);rects.append((lo,hi))
   vol=check(world.astype(np.float32),f)
   triangles.append(world[f])
   log.append(f'{material} {pi+1} {n:<8}   {len(f):5} triangles   {size.round(3)} mm   {vol/1000:.3f} cm3')
   label=f'{names[n]} {counter:02}'
   obj=E.SubElement(res,'object',id=str(a),type='model',name=label)
   mesh=E.SubElement(obj,'mesh');vs=E.SubElement(mesh,'vertices');fs=E.SubElement(mesh,'triangles')
   for q in v:E.SubElement(vs,'vertex',x='%.9g'%q[0],y='%.9g'%q[1],z='%.9g'%q[2])
   for i,j,k in f:E.SubElement(fs,'triangle',v1=str(i),v2=str(j),v3=str(k))
   parent=E.SubElement(res,'object',id=str(b),type='model',name=label)
   E.SubElement(E.SubElement(parent,'components'),'component',objectid=str(a),transform=shift(*t))
   E.SubElement(build,'item',objectid=str(b),transform=shift(*globalshift))
   co=E.SubElement(cfg,'object',id=str(b));meta(co,name=label,extruder=1)
   E.SubElement(co,'metadata',face_count=str(len(f)))
   part=E.SubElement(co,'part',id=str(a),subtype='normal_part',uuid=uid((material,a)));meta(part,name=label,matrix=f'1 0 0 {x} 0 1 0 {y} 0 0 1 {t[2]} 0 0 0 1')
   E.SubElement(part,'mesh_stat',face_count=str(len(f)),edges_fixed='0',degenerate_facets='0',facets_removed='0',edges_reversed='0',backwards_edges='0')
   meta(E.SubElement(plate,'model_instance'),object_id=b,instance_id=0,identify_id=counter+1000)
  stl('print/STL/'+material+'_'+title+'.stl',np.vstack(triangles))
 for p in pl:cfg.append(p)
 E.SubElement(cfg,'assemble')
 with zipfile.ZipFile(name,'w',compression=zipfile.ZIP_DEFLATED) as z:
  z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/><Default Extension="config" ContentType="application/xml"/></Types>')
  z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
  z.writestr('3D/3dmodel.model',xml(root));z.writestr('Metadata/model_settings.config',xml(cfg))
 m=lib3mf.get_wrapper().CreateModel();r=m.QueryReader('3mf');r.ReadFromFile(os.path.abspath(name));it=m.GetMeshObjects();count=0
 while it.MoveNext():
  ob=it.GetCurrentMeshObject();assert ob.IsManifoldAndOriented() and ob.IsValid();count+=1
 assert count==counter and r.GetWarningCount()==0
 print(name,count,'warnings',r.GetWarningCount())
 for j in range(min(3,r.GetWarningCount())):print(r.GetWarning(j))
open('print/Geometry_checks.txt','w').write('R7 geometry only. Millimetres. Each 3MF component passed lib3mf validity and manifold orientation tests. Nominal volumes are solid-equivalent. No slicing, airflow or physical qualification.\n\n'+'\n'.join(log)+'\n')

for n in ['seal1','seal2','seal3','plug10','plug12','plug14']:
 v,f=load(n)
 stl('print/STL/TPU_'+names[n].replace(' ','_').replace('.','p')+'.stl',v[f])
for n,cx in [('R710',-36),('R711',6),('R5_18',0),('R5_20',0)]:
 v= np.load('work/'+n+'.npz')['v']
 for x in (-52.5,52.5):
  for y in (-52.5,52.5):
   d=np.linalg.norm(v[:,:2]-[cx+x,y],axis=1);d=d[v[:,2]>129.95] if n.startswith('R7') else d
   assert abs(d.min()-(2.6 if n.startswith('R7') else 2.3))<.001 and sum(d<2.61)>30
 print(n,'four aligned holes')
for file in sorted(Path('print/STL').glob('*.stl')):
 t=np.frombuffer(file.read_bytes()[84:],dtype=[('n','3f4'),('v','(3,3)f4'),('b','u2')])['v']
 v,f=np.unique(t.reshape(-1,3),axis=0,return_inverse=True);f=f.reshape(-1,3)
 e=np.concatenate([f[:,[i,(i+1)%3]] for i in range(3)])
 k,l=connected_components(sp.csr_matrix((np.ones(len(e)),e.T),shape=(len(v),len(v))),directed=False)
 for j in range(k):
  vs,ix=np.unique(t[l[f[:,0]]==j].reshape(-1,3),axis=0,return_inverse=True)
  check(vs,ix.reshape(-1,3))
 print(file.name,k)
