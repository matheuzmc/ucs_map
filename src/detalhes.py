# Executed after the main blocks have been exported
surf('Bosques',wood,'#85AD88',.12,80)
surf('Praca',plaza,'#D1BEA5',.31)
surf('Fonte',pool,'#45ABBA',.52)
surf('Mosaico',radial,'#FFEDD2',.45)
surf('Vagas',paint,'#f4f4e3',.26)
surf('Travessias',crossings,'#FEFCF0',.54)
for g,name in [(plaza,'Praça central'),(pool,'Espelho de água'),(wood,'Vegetação agrupada'),(pier,'Píer sul'),(pier2,'Plataforma'),(track,'Pista de atletismo'),(pitch,'Campo de futebol'),(merge(walks),'Passagens cobertas'),(merge(steps),'Degraus em arco'),(parking,'Estacionamentos'),(paths,'Percursos a pé'),(crossings,'Travessias aproximadas')]:
 feature(g.intersection(boundary).simplify(.08),tipo='detalhe',nome=name)
def slab(g,bottom,top,flat=None):
 parts=[]
 for a in polys(g):
  p,f,_=tri(a,22)
  z0=altitude(p) if flat is None else np.full(len(p),flat)
  u=xyz(p,z0+top);l=xyz(p,z0+bottom)
  parts.extend([skirt(u,sides(f),l[:,1]),tm.Trimesh(u,f,process=False),tm.Trimesh(l,f[:,::-1],process=False)])
 return parts
def roof(g,h,dz,k=.32):
 points=np.asarray(g.exterior.coords)[:-1]
 center=np.array(g.centroid.coords[0])
 roof=xyz(points,np.full(len(points),h))
 crown=xyz(center+(points-center)*k,np.full(len(points),h+dz))
 return tm.convex.convex_hull(np.vstack([roof,crown]))
def post_mesh(x,y,z,r,h):
 m=tm.creation.cylinder(radius=r,height=h,sections=6)
 m.apply_transform(tm.transformations.rotation_matrix(np.pi/2,[1,0,0]))
 m.apply_translation([x,y+h/2,z]);return m
save('Arquibancada','Arquibancada',[m for j,g in enumerate(steps) for m in slab(g,-.15,.64+j*.32)],'#ECD8B9')
save('Pieres','Pieres',slab(pier,.37,1.02,wz[2])+slab(pier2,.37,.99,wz[1]),'#BB875E')
save('Convivencia','Convivencia',[roof(roof14,meta['UCS_14']['anchor'][1]+799.98,4.3,.7)],'#C48451')
save('Tendas','Tendas',[roof(pg,meta['UCS_11']['anchor'][1]+799.98,3.5,.08) for pg in roof11],'#FFF4DC')
spans=[];supports=[]
for g in walks:
 spans+=slab(g,3.35,3.82)
 for part in polys(g):
  for p in list(part.exterior.segmentize(28).coords)[:-1:2]:
   point=np.array([p]);supports.append(post_mesh(*xyz(point,altitude(point)-.3)[0],.18,3.85))
save('Passarelas','Passarelas',spans,'#458880')
save('Pilares','Pilares',supports,'#697B75')
# Simple masses sampled within the canopy zones, never individual surveyed trees
rng=np.random.default_rng(1729)
trunks=[];crowns=[[],[],[]]
xx,yy=np.meshgrid(np.arange(-600,1435,20),np.arange(40,1755,20))
candidates=np.c_[xx.ravel(),yy.ravel()]+rng.uniform(-5,5,(xx.size,2))
pts=candidates[sh.contains_xy(wood.buffer(-4),*candidates.T)]
for x,y,z in xyz(pts,altitude(pts)):
 rad=rng.uniform(3.2,6.1)
 ht=rng.uniform(4.4,7)
 trunks.append(post_mesh(x,y-.5,z,.32,ht))
 canopy=tm.creation.icosphere(subdivisions=1)
 canopy.apply_scale([rad,rad*rng.uniform(.8,1.26),rad]);canopy.apply_translation([x,y+ht,z])
 crowns[rng.integers(3)].append(canopy)
save('Troncos','Troncos',trunks,'#927254')
for j,c in enumerate(crowns):save('Copas'+str(j),'Copas',c,['#518976','#7D9F71','#639778'][j])
print('vegetacao',len(pts))
