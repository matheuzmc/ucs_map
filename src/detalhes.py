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
# A extremidade da plataforma da praça é coberta na vista aérea.
abrigo=[roof(plataforma,wz[1]+4,1.3,.22)]
for p in np.array(plataforma.buffer(-1.5,join_style=2).exterior.coords)[:-1]:
 abrigo.append(post_mesh(*xyz(p.reshape(1,2),np.array([wz[1]+.6]))[0],.18,3.45))
save('Pieres','Pieres',abrigo+slab(pier,.37,1.02,wz[2])+slab(pier2,.37,.99,wz[1])+slab(pier3,.37,.94,wz[0]),'#BB875E')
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
xx,yy=np.meshgrid(np.arange(-600,1640,20),np.arange(40,1755,20))
candidates=np.c_[xx.ravel(),yy.ravel()]+rng.uniform(-5,5,(xx.size,2))
pts=candidates[sh.contains_xy(wood.buffer(-4),*candidates.T)]
for x,y,sul in xyz(pts,altitude(pts)):
 rad=rng.uniform(3.2,6.1)
 ht=rng.uniform(4.4,7)
 trunks.append(post_mesh(x,y-.5,sul,.32,ht))
 canopy=tm.creation.icosphere(subdivisions=1)
 canopy.apply_scale([rad,rad*rng.uniform(.8,1.26),rad]);canopy.apply_translation([x,y+ht,sul])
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

# Revisão por setor. As linhas de telhado são aproximadas, sem levantamento de altura.
leste_coberturas=[
 telhado(70,'1294 179 1338 152 1382 224 1338 251',2.6),
 telhado(70,'1339 151 1365 135 1390 176 1365 191',1.65),
 telhado(71,'1354 253 1406 222 1458 306 1406 337',3.1),
 telhado(72,'1457 386 1493 388 1491 452 1455 450',1.9),
 telhado(73,'1495 514 1521 515 1521 548 1494 547',1.1)]
save('CoberturasLeste','CoberturasLeste',leste_coberturas,'#CAD4D5')
ceramica=[telhado(73,'1496 442 1521 442 1521 511 1495 511',1.7),
          roof(blocks[73][2],nivel(74)-.03,2.1,.33),
          roof(recorte(28,box(1217,589,1260,622)).convex_hull,nivel(28)-.02,2.7,.3),
          telhado(28,'1221 611 1247 611 1246 652 1228 652',2),
          telhado(39,'1013 1309 1036 1320 1051 1284 1031 1275',2.2)]
for i in (32,33,34):
 ceramica.append(roof(blocks[i-1][2].convex_hull,nivel(i)-.03,1.7,.26))
save('Telhas','Telhas',ceramica,'#BD7957')
alas=[
 telhado(1,'120 240 161 245 151 349 110 345',1.8),
 roof(blocks[1][2],nivel(2)-.02,2.3,.4),
 telhado(3,'218 299 258 291 281 424 240 432',1.1),
 telhado(9,'630 313 655 361 768 293 747 252',1.9),
 telhado(9,'644 232 668 219 755 377 732 390',1.3),
 telhado(15,'246 760 253 812 343 803 334 753',2.0),
 telhado(15,'255 817 300 813 310 890 262 897',2.35),
 telhado(17,'773 787 799 773 810 793 784 808',1.5),
 telhado(18,'789 847 826 829 884 948 842 967',1.35),
 telhado(24,'843 344 881 329 932 462 893 479',2.2),
 telhado(35,'960 1041 986 1039 990 1159 961 1160',1.8),
 telhado(36,'1033 1089 1076 1084 1086 1148 1041 1154',1.9),
 telhado(37,'1042 1162 1044 1187 1098 1180 1095 1156',1.65),
 telhado(42,'1025 1566 1084 1554 1100 1665 1049 1678',2.1),
 telhado(43,'836 1674 837 1718 1023 1701 1015 1657',1.4),
 telhado(49,'-340 456 -340 485 -253 481 -254 455',1.3),
 telhado(61,'-190 379 -135 378 -134 446 -189 448',1.5)]
for i,g,h in [(12,box(575,546,622,601),1.3),(12,box(535,550,573,590),.8),
              (51,box(-444,353,-416,377),2.5),(51,box(-494,363,-478,398),1.55),
              (43,box(849,1687,881,1703),3.1),(43,box(936,1680,965,1697),3.1),
              (43,box(886,1674,928,1715),2.35),(68,box(431,409,545,469),.88)]:
 alas+=slab(recorte(i,g),-.03,h,nivel(i))
save('Telhados','Telhados',alas,'#D6DDDC')
# Planos claros e escuros, marcas das cumeeiras e platibandas.
frisos=[]
for i in [8,12,15,18,21,22,25,29,30,35,43,48,50,51,52,63,68,69,72,73]:
 g=blocks[i-1][2].buffer(-.45,join_style=2)
 frisos+=slab(g.difference(g.buffer(-.8,join_style=2)),0,.55,nivel(i))
save('Platibandas','Platibandas',frisos,'#96ACAE')
surf('Areia',areia,'#E9D8AE',.19)
surf('Saibro',saibro,'#C48968',.19)
surf('Quadra',quadra,'#779697',.19)
surf('Canteiros',canteiros,'#92B480',.22)
surf('Calcadas',roads.buffer(3.1).difference(merge([roads,footprints,wet,secondary,parking])),'#DEDCD3',.28)
surf('EixoGraziotin',strip(east,.72,True).intersection(roads).difference(merge([Point(x,y).buffer(r+w/2) for x,y,r,w in circles])),'#F5E4AC',.5)
# Cercamento esquemático, redes e balizas. As posições seguem as quadras, não um cadastro.
grades=[]
for g in [saibro,quadra]:
 for p in np.array(g.exterior.segmentize(10).coords)[:-1]:
  q=p.reshape(1,2)
  grades.append(post_mesh(*xyz(q,altitude(q))[0],.095,2.55))
 grades+=slab(g.boundary.buffer(.18),2.35,2.5)
grades+=slab(strip('1236 332 1272 332',.42),.22,1.15)
for y in (412,627):
 pontos=np.array([[1093,y],[1109,y]])
 cota=altitude(pontos)
 for pt in xyz(pontos,cota):
  grades.append(post_mesh(*pt,.14,2.62))
 grades+=slab(box(1093,y-.28,1109,y+.28),2.46,2.63)
save('Balizas','Balizas',grades,'#FFFDF0')
for g,n in [(pier3,'Píer do lago menor'),(canteiros,'Canteiros dos estacionamentos'),
            (arco,'Rua 44 05 27 • trecho norte'),(retorno,'Caminho de retorno pelo bosque'),
            (ramal,'Acesso de Grandes Animais'),(patio_vet,'Pátio de Grandes Animais'),
            (Point(1304,538),'Praça do Lago')]:
 feature(g,tipo='detalhe',nome=n)
