from campus import *
import triangle as tr, trimesh as tm, shapely as sh
import json, math, csv,base64,struct
from pathlib import Path
from scipy.ndimage import map_coordinates
from pyproj import Geod
from locate import lonlat,tile
out=Path('../../UCS-detalhada')
out.mkdir(exist_ok=True)
s=.923
x0,y0=730,536
def ll(x,y):return lonlat(93822+(238.4+x*s)/256,153285+(248.4+y*s)/256,18)
lon,lat=ll(x0,y0)
geod=Geod(ellps='WGS84')
sx=geod.inv(lon,lat,*ll(x0+1,y0))[2]; sy=geod.inv(lon,lat,*ll(x0,y0+1))[2]
print(sx,sy,lon,lat)
def xyz(p,z):
 x,y=p.T
 return np.column_stack(((x-x0)*sx,z-800,(y-y0)*sy))
# FABDEM V1-2 S30W052, janela de 60 × 45 a partir da coluna 3025 e linha 565.
dat=np.load('fabdem-ucs.npy',allow_pickle=False)
def raw(p):
 x,y=p.T
 indices=[(-29-(lat-(y-y0)*sy/110839))*3600-565, (lon+(x-x0)*360*s/2**26+52)*3600-3025]
 assert all(np.all((v>=0)&(v<=n-1)) for v,n in zip(indices,dat.shape)), "Fora da janela FABDEM"
 return map_coordinates(dat,indices,order=1,output=float)
wz=[np.median(raw(np.array(g.exterior.coords))) for g in water]
def altitude(p):
 z=raw(p)
 for g,h in zip(water,wz):
  a,b,c,d=g.bounds
  keep=np.where((p[:,0]>=a-14)&(p[:,0]<=c+14)&(p[:,1]>=b-14)&(p[:,1]<=d+14))[0]
  wt=np.clip(1-sh.distance(g,sh.points(p[keep]))/14,0,1)
  z[keep]+=wt*(h-z[keep])
 return z
def polys(g):
 if g.is_empty:return
 if g.geom_type=='Polygon':
  if g.area>.01:yield orient_polygons(g)
 elif hasattr(g,'geoms'):
  for r in g.geoms: yield from polys(r)
def tri(g,area=32):
 v=[];e=[];holes=[]
 for i,r in enumerate([g.exterior,*g.interiors]):
  a=np.array(r.coords)[:-1];n=len(v)
  v.extend(a);e.extend([[n+j,n+(j+1)%len(a)] for j in range(len(a))])
  if i:holes.append(list(Polygon(r).representative_point().coords)[0])
 t={'vertices':v,'segments':e}
 if holes:t['holes']=holes
 r=tr.triangulate(t,'pQ'+('q20a'+str(area) if area else ''))
 return r['vertices'],r['triangles'][:,::-1],r['segments']
scene=tm.Scene()
meta={};geo=[]
def feature(g,**props):
 def xy(x,y,z=None):
  a,b=zip(*(ll(u,v) for u,v in zip(x,y)))
  return np.round(a,8),np.round(b,8)
 from shapely.ops import transform
 geo.append(dict(type='Feature',properties=props,geometry=sh.geometry.mapping(transform(xy,g))))
def save(name,group,meshes,col,**props):
 if not meshes:return
 m=tm.util.concatenate(meshes)
 m.visual=tm.visual.TextureVisuals(material=tm.visual.material.PBRMaterial(name=group,baseColorFactor=tm.visual.color.hex_to_rgba(col),metallicFactor=0,roughnessFactor=.96,doubleSided=True))
 if group=="Edificacoes":
  m.unmerge_vertices();m.vertex_normals=np.repeat(m.face_normals,3,axis=0)
 scene.add_geometry(m,geom_name=name,node_name=name)
 meta[name]=dict(group=group,**props)
def surf(name,geom,col,h,area=26):
 parts=[]
 for g in polys(sh.set_precision(geom.intersection(boundary),.05)):
  p,f,_=tri(g,area)
  parts.append(tm.Trimesh(xyz(p,altitude(p)+h),f,process=False))
 save(name,name,parts,col)
def skirt(v,edges,bottom):
 j,i=edges.T;n=len(v)
 b=v.copy();b[:,1]=bottom
 return tm.Trimesh(np.vstack([v,b]),np.vstack([np.c_[i,j,j+n],np.c_[j+n,i+n,i]]),process=False)
def sides(f):
 e=np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]])
 _,k,cnt=np.unique(np.sort(e,axis=1),axis=0,return_index=True,return_counts=True)
 return e[k[cnt==1]]
p,f,_=tri(orient_polygons(boundary),36)
z=altitude(p)
v=xyz(p,z)
print('z',z.min(),z.max(),'area ha',boundary.area*sx*sy/10000,'lagos',wz)
save('Relevo','Relevo',[tm.Trimesh(v,f,process=False)],'#C9D2BF')
fundo=5*math.floor((v[:,1].min()-3)/5)
side=skirt(v,sides(f),fundo)
base=v.copy();base[:,1]=fundo
save('Base','Base',[side,tm.Trimesh(base,f[:,::-1],process=False)],'#93A49A')
feature(boundary,tipo='limite',nome='UCS e Hospital Geral')
feature(chapel,tipo='referencia',nome='Capela Ecumênica • localização aproximada')
# Contour segments for the viewer, with actual altitudes
lines=[]
for lev in range(5*math.ceil(z.min()/5),math.ceil(z.max()),5):
 sel=f[((z[f].min(1)<lev)&(z[f].max(1)>=lev))]
 a,b=sel.ravel(),np.roll(sel,-1,axis=1).ravel()
 m=(z[a]<lev)!=(z[b]<lev)
 a,b=a[m],b[m]
 u=v[a]+(v[b]-v[a])*((lev-z[a])/(z[b]-z[a]))[:,None];u[:,1]+=.095
 lines.extend(u.round(3).tolist())
for i,g in enumerate(water):
 feature(g,tipo='lago',nome='Lago '+str(i+1),cota_aprox=round(wz[i],1))
surf('Lagos',merge(water),'#58B4C4',.24)
surf('Esportes',sports,'#8CAD90',.15)
surf('Pista',track,'#D2B395',.20)
surf('Linhas',mark,'#FBF9EB',.27)
surf('Estacionamentos',parking,'#AEBBB8',.16)
surf('Caminhos',paths,'#F8F6EC',.23)
surf('Acessos',secondary,'#F0F2ED',.33)
surf('Vias',roads,'#859798',.45)
surf('Faixas',merge([strip(north,.95,1),strip(south,.95,1)]).difference(merge([Point(x,y).buffer(r+w/2) for x,y,r,w in circles])),'#FDF9E5',.53)
for i,(name,h,g) in enumerate(blocks,1):
 p,f,_=tri(orient_polygons(g),None)
 q=np.array(g.centroid.coords);ground=altitude(q)[0];top=ground+h
 verts=xyz(p,np.full(len(p),top));bottom=altitude(p)-800-.65
 assert bottom.max()<top-800,(name,top,bottom)
 e=sides(f);side=skirt(verts,e,bottom)
 b=verts.copy();b[:,1]=bottom
 mesh=tm.util.concatenate([side,tm.Trimesh(verts,f,process=False),tm.Trimesh(b,f[:,::-1],process=False)])
 mesh.merge_vertices()
 assert mesh.is_watertight and mesh.volume>0,(name,mesh.volume)
 obj='UCS_%02d'%i
 anchor=xyz(q,np.array([top]))[0].round(2).tolist()
 save(obj,'Edificacoes',[mesh],'#FFF9EA',name_pt=name,height=h,alt=round(ground,2),anchor=anchor,area=round(g.area*sx*sy))
 feature(g,tipo='edificacao',nome=name,id=obj,altura_est_m=h,solo_aprox_m=round(ground,2))
exec(compile(Path("detalhes.py").read_text(),"detalhes.py","exec"),globals().copy())
feature(roads.intersection(boundary),tipo='vias',nome='Contorno viário')
feature(secondary.intersection(boundary),tipo='vias',nome='Acessos internos')
feature(sports.intersection(boundary),tipo='esporte',nome='Áreas esportivas')
(out/'implantacao.geojson').write_text(json.dumps(dict(type='FeatureCollection',features=geo),ensure_ascii=False))
credits='FABDEM V1-2 • Hawker et al. • https://doi.org/10.5523/bris.s5hqmjcdj8yo2ibzi9b4ew3sn • CC BY-NC-SA 4.0 • '+open('readme.txt').read().split('the below statements, as per the requirment of the original license.')[1].split('The original license')[0].strip()
config=dict(lake=xyz(np.array([[1304,538]]),np.array([wz[1]]))[0].tolist(),chapel=xyz(np.array(chapel.coords),altitude(np.array(chapel.coords)))[0].tolist(),meta=meta,sx=sx,sy=sy,lat=lat,lon=lon,step=s*360/2**26,area=boundary.area*sx*sy/10000,lo=z.min(),hi=z.max(),credits=credits)
def post(tree):
 tree['asset']['copyright']=credits
 tree['scenes'][0]['extras']=dict(lat=lat,lon=lon,altitude_origin=800,axes='X east, Y up, Z south',license='CC BY-NC-SA 4.0')
 for node in tree['nodes']:
  if node['name'] in meta:node['extras']=meta[node['name']]
glb=tm.exchange.gltf.export_glb(scene,tree_postprocessor=post,include_normals=True)
(out/'UCS.glb').write_bytes(glb)
Path('config.json').write_text(json.dumps(config,ensure_ascii=False))
Path('linhas.json').write_text(json.dumps(lines,separators=(',',':')))
with (out/'altitudes.csv').open('w') as fp:
 writer=csv.writer(fp);writer.writerow(['longitude','latitude','FABDEM_EGM2008_m','x_leste_m','z_sul_m'])
 for i,j in np.ndindex(dat.shape):
  a,b=(3025+j)/3600-52,-29-(565+i)/3600
  X,Y=tile(a,b,18);x,y=((X-93822)*256-238.4)/s,((Y-153285)*256-248.4)/s
  if boundary.contains(Point(x,y)):writer.writerow([round(a,9),round(b,9),round(float(dat[i,j]),3),round((x-x0)*sx,3),round((y-y0)*sy,3)])
print(len(glb),len(lines))
