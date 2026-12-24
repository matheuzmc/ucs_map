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

# Os volumes principais continuam consultáveis sob as coberturas esquemáticas.
surf('Patios',paving,'#B8B6AC',.18)
feature(paving.simplify(.1),tipo='detalhe',nome='Pátios de acesso')
def nivel(i):
 return meta[f'UCS_{i:02d}']['anchor'][1]+800
def recorte(i,g):
 return g.intersection(blocks[i-1][2].buffer(-.25,join_style=2))
def telhado(i,s,dz):
 # A primeira aresta corresponde à empena. O comprimento acompanha a cumeeira.
 p=coords(s)
 z=nivel(i)-.03
 linha=np.array([(p[0]+p[1])/2,(p[2]+p[3])/2])
 return tm.convex.convex_hull(xyz(np.vstack((p,linha)),np.array([z]*4+[z+dz]*2)))
coberturas=[
 telhado(67,'990 136 1069 95 1114 184 1035 225',3.2),
 telhado(23,'924 193 961 175 1011 282 971 302',2.4),
 telhado(8,'507 352 507 396 611 396 611 352',1.9),
 telhado(4,'316 302 353 291 390 436 352 447',2.3),
 telhado(19,'834 800 869 781 897 831 862 851',2.2),
 telhado(19,'879 778 911 762 939 815 906 832',2.2),
 telhado(20,'885 882 905 872 954 970 935 980',1.8),
 telhado(20,'946 850 965 838 1015 949 995 959',1.8),
 telhado(16,'627 752 643 732 727 782 712 802',2.0),
 telhado(12,'524 448 565 453 565 504 524 504',1.6),
 telhado(12,'576 453 617 449 617 505 576 505',1.6),
 telhado(29,'1344 775 1388 794 1356 853 1315 836',1.8),
 telhado(30,'1311 852 1355 865 1335 934 1291 924',1.8)]
# Distribuir alturas ao redor do recuo quadrangular do edifício sul.
recuo=box(684,864,705,888)
anel=blocks[68][2].buffer(-1,join_style=2).difference(merge([recuo,box(703,862,729,872)]))
coberturas+=slab(anel,-.03,1.38,nivel(69))
coberturas+=slab(recorte(69,box(707,843,725,861)),1.3,3.15,nivel(69))
for x in [-525,-502,-479,-415,-390,-366]:
 for y in [443,462]:
  coberturas+=slab(recorte(48,box(x-3,y-3,x+3,y+3)),0,1.35,nivel(48))
save('Coberturas','Coberturas',coberturas,'#D9DFDC')
save('Reitoria','Reitoria',[
 telhado(41,'844 1412 863 1403 978 1640 959 1650',3.1),
 telhado(41,'849 1411 862 1435 920 1409 905 1382',2.4),
 telhado(41,'918 1512 933 1538 957 1526 944 1501',2.2),
 telhado(41,'964 1616 978 1642 1014 1623 1000 1594',2.7)],
 '#B27250')
# Faixas escuras visíveis na cobertura da academia. Uso técnico não confirmado.
bandas=slab(recorte(69,recuo),0,.12,nivel(69))
for x,y in [(1151,113),(1162,116),(1173,119),(1184,122)]:
 for j in range(4 if x<1170 else 10):
  g=affinity.rotate(box(x-4,y+j*11.5,x+4,y+10.5+j*11.5),17,origin=(x,y))
  bandas+=slab(recorte(26,g),0,.36,nivel(26))
save('FaixasTelhado','FaixasTelhado',bandas,'#425C68')
# A rotatória principal tem uma composição radial. A altura é ilustrativa.
rot=Point(67,509)
rot_z=float(altitude(np.array([[67,509]]))[0])
estrela=[]
for j in range(6):
 a=.25+j*np.pi/3
 v=np.array([np.cos(a),np.sin(a)]);norm=np.array([-v[1],v[0]])
 center=np.array([67,509])
 pts=np.array([center+v*t+norm*u for t,u in [(1,-3),(1,3),(26,0),(1,0)]])
 estrela.append(tm.convex.convex_hull(xyz(pts,rot_z+np.array([.02,.02,.6,7.5]))))
save('Rotatoria','Rotatoria',estrela,'#385C56')
feature(rot,tipo='referencia',nome='Elemento radial da rotatória')
