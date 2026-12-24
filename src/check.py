import json,base64,numpy as np,csv,trimesh as tm,shapely as sh
from pathlib import Path
from shapely.geometry import shape,Point
d=Path('../../UCS-detalhada')
import hashlib
def geo(dd):
 return json.loads((dd/'implantacao.geojson').read_text())['features']
g=geo(d)
b=shape(g[0]['geometry'])
assert all(shape(x['geometry']).is_valid for x in g)
print('altitudes in bounds')
rows=list(csv.DictReader(open(d/'altitudes.csv')))
assert all(b.contains(Point(float(x['longitude']),float(x['latitude']))) for x in rows)
assert len(rows)==455
from campus import boundary_anterior, boundary, blocks, roads, ramal, secondary
assert boundary_anterior.difference(boundary).area<1e-6 and not boundary.interiors
cfg=json.loads(Path('config.json').read_text())
assert 38.35<cfg['area']<38.36
raw=(d/'altitudes.csv').read_bytes().splitlines(keepends=True)
originais=[raw[0]]+[line for line,r in zip(raw[1:],rows) if boundary_anterior.contains(
 Point(730+float(r['x_leste_m'])/cfg['sx'],536+float(r['z_sul_m'])/cfg['sy']))]
assert len(originais)==418
assert hashlib.sha256(b''.join(originais)).hexdigest()=='61513f84a945fd73a75341b52a9b18175a68a8651ba4992a65b5c1b2a4702c13'
assert secondary.intersection(roads).area<1e-6
assert secondary.intersection(ramal).area>0
assert roads.intersects(ramal) and ramal.distance(blocks[71][2])<2
assert all(boundary.covers(g) and g.disjoint(boundary_anterior) for n,h,g in blocks[69:75])
assert hashlib.sha256((d/'altitudes.csv').read_bytes()).hexdigest()=='c3eb79251b0173d7aecfd912a77109fdd1c07dc5d6f14e3b344424c145053fb6'
html=(d/'UCS-3D.html').read_bytes()
assert all(x not in html for x in [b'id="zones"',b'id="sat"',b'google.com/maps',b'Enquadrar setor'])
obj=tm.load(d/'UCS.glb',force='scene')
assert base64.b64encode((d/'UCS.glb').read_bytes()) in (d/'UCS-3D.html').read_bytes()
assert {'Caminhos','Calcadas'}.isdisjoint(obj.geometry)
assert {'Acessos','Vias','Passarelas','Travessias','Vagas'} <= set(obj.geometry)
assert not any(f['properties'].get('nome')=='Percursos a pé' for f in g)
for k,m in obj.geometry.items():
 if k.startswith('UCS_'):
  m.merge_vertices(merge_norm=True,merge_tex=True)
  assert m.is_watertight and m.volume>0,k
print(len(obj.geometry),obj.bounds)
print('Areas')
for x in g:
 n=x['properties'].get('nome','')
 if n.startswith(('CETEC','Bloco S','Bloco A','Hospital Geral','Bloco B','Centro Clínico UCS')):print(n,shape(x['geometry']).centroid,x['properties'].get('solo_aprox_m'))

edificios={x['properties']['id']:shape(x['geometry']) for x in g if x['properties']['tipo']=='edificacao'}
assert len(edificios)==78
assert obj.geometry['Base'].bounds[0,1]<obj.geometry['Relevo'].bounds[0,1]-2
assert np.allclose(obj.geometry['Relevo'].bounds[:,1]+800,[cfg['lo'],cfg['hi']])
assert all(roads.intersection(g).area<1e-6 for n,h,g in blocks)
for key in edificios:
 footprint=edificios[key]
 assert b.buffer(1e-8).covers(footprint)
 assert all(footprint.intersection(other).area<1e-15 for name,other in edificios.items() if name!=key)
assert {'CoberturasLeste','Telhas','Telhados','Balizas','Coberturas','Rotatoria','Reitoria','FaixasTelhado','Patios'} <= set(obj.geometry)
