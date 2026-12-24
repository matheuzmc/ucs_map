from build import *
import ezdxf
from pyproj import Transformer
doc=ezdxf.new('R2010',units=ezdxf.units.M)
msp=doc.modelspace()
proj=Transformer.from_crs(4326,31982,always_xy=True)
for lay,col in [('PERIMETRO',7),('VIAS',8),('ACESSOS',9),('CURVAS_5M',34),('LAGOS',151),('ESPORTE',92),('PATIO',9),('CAMINHOS',9),('BLOCOS',7),('PRACA',32),('PASSARELAS',4),('PIER',34),('BOSQUES',92),('PISCINA',5),('DEGRAUS',42),('TRAVESSIAS',8)]:
 doc.layers.add(lay,color=col)
def utm(p,alt=None):
 xy=np.array([ll(*pt) for pt in p])
 return np.column_stack([*proj.transform(*xy.T),altitude(p) if alt is None else np.full(len(p),alt)]).round(4)
def draw(pts,lay,closed=True):
 msp.add_polyline3d(pts,close=closed,dxfattribs={'layer':lay})
for a,h,g in blocks:
 p=np.array(g.exterior.coords)[:-1]; z=altitude(np.array(g.centroid.coords))[0]+h
 bot=utm(p);roof=utm(p,z)
 draw(roof,'BLOCOS')
 draw(utm(np.array(g.exterior.segmentize(10).coords)[:-1]),'BLOCOS')
 for u,b in zip(roof,bot):msp.add_line(u,b,dxfattribs={'layer':'BLOCOS'})
for shape,lay in [(boundary,'PERIMETRO'),(roads,'VIAS'),(secondary,'ACESSOS'),(paths,'CAMINHOS'),(parking,'PATIO'),(paving,'PATIO'),(sports,'ESPORTE'),(track,'ESPORTE'),(mark,'ESPORTE')]:
 for g in polys(shape.intersection(boundary)):
  for r in [g.exterior,*g.interiors]:
   draw(utm(np.array(r.segmentize(10).coords)[:-1]),lay)
for a,h in zip(water,wz):draw(utm(np.array(a.exterior.coords)[:-1],h),'LAGOS')
for g,lay,dz in [(plaza,'PRACA',.31),(pool,'PISCINA',.52),(wood,'BOSQUES',.12),(merge(walks),'PASSARELAS',3.82),(pier,'PIER',1.02),(pier2,'PIER',.99),(pier3,'PIER',.94),(canteiros,'BOSQUES',.20),(crossings,'TRAVESSIAS',.54),*[(st,'DEGRAUS',.64+.32*j) for j,st in enumerate(steps)]]:
 for part in polys(g):
  for r in [part.exterior,*part.interiors]:
   pts=utm(np.array(r.segmentize(10).coords)[:-1]);pts[:,2]+=dz
   if lay=='PIER':pts[:,2]=(wz[2] if g is pier else wz[1] if g is pier2 else wz[0])+dz
   draw(pts,lay)
c=np.array(lines).reshape(-1,2,3)
for lev in np.unique(c[:,0,1]):
 seg=c[c[:,0,1]==lev][:,:,[0,2]]
 ml=sh.line_merge(sh.multilinestrings(seg))
 for l in sh.get_parts(ml):
  p=np.array(l.coords)/[sx,sy]+[x0,y0]
  if len(p)>1: draw(utm(p,round(lev+800)),'CURVAS_5M',False)
center=proj.transform(lon,lat)
print('Centro UTM',center)
doc.set_modelspace_vport(1030,center=(center[0]-145,center[1]-168))
doc.header['$PROJECTNAME']='UCS | SIRGAS 2000 UTM 22S | FABDEM Hawker et al. CC BY-NC-SA 4.0'
doc.saveas(out/'UCS-esqueleto.dxf')
d=ezdxf.readfile(out/'UCS-esqueleto.dxf')
print('CAD',len(d.modelspace()),d.audit().errors)
