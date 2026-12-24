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
assert len(rows)==417
assert hashlib.sha256((d/'altitudes.csv').read_bytes()).hexdigest()=='61513f84a945fd73a75341b52a9b18175a68a8651ba4992a65b5c1b2a4702c13'
html=(d/'UCS-3D.html').read_bytes()
assert all(x not in html for x in [b'id="zones"',b'id="sat"',b'google.com/maps',b'Enquadrar setor'])
obj=tm.load(d/'UCS.glb',force='scene')
assert base64.b64encode((d/'UCS.glb').read_bytes()) in (d/'UCS-3D.html').read_bytes()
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
assert len(edificios)==69
for key in ['UCS_16','UCS_19','UCS_67','UCS_68','UCS_69']:
 footprint=edificios[key]
 assert b.buffer(1e-8).covers(footprint)
 assert all(footprint.intersection(other).area<1e-15 for name,other in edificios.items() if name!=key)
assert {'Coberturas','Rotatoria','Reitoria','FaixasTelhado','Patios'} <= set(obj.geometry)
