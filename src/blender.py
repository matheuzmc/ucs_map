import bpy,os,mathutils,math
import bmesh
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.read_factory_settings(use_empty=True)
path=os.path.abspath('../../UCS-detalhada')
bpy.ops.import_scene.gltf(filepath=path+'/UCS.glb')
sc=bpy.context.scene
print([(x.name,x.get('name_pt')) for x in sc.objects][:5])
groups={}
for obj in list(sc.objects):
 if obj.type!='MESH':continue
 n=obj.name
 if n in ['Copas0','Copas1','Copas2','Bosques','Troncos']:group='07 · Arborização'
 elif n in ['Praca','Fonte','Arquibancada','Mosaico','Pieres','Convivencia','Tendas']:group='08 · Praças e píeres'
 elif n in ['Passarelas','Pilares']:group='09 · Passarelas'
 elif n in ['UCS_67','UCS_68','UCS_69','Coberturas','FaixasTelhado']:group='01 · Campus'
 elif n=='Reitoria':group='02 · CETEC e Bloco S'
 elif n in ['UCS_66','UCS_78']:group='03 · HG e Centro Clínico'
 elif n=='CoberturasLeste' or n.startswith('UCS_') and 70<=int(n[4:])<=75:group='10 · Leste e Grandes Animais'
 elif n in ['UCS_76','UCS_77','Telhados','Telhas','Platibandas']:group='01 · Campus'
 elif n.startswith('UCS_'):
  k=int(n.split('_')[1]);group='01 · Campus' if k<=34 and k!=22 else ('02 · CETEC e Bloco S' if k<48 else '03 · HG e Centro Clínico')
 elif n in ['Base','Relevo']:group='04 · Terreno'
 elif n in ['Linhas','Pista','Esportes','Lagos','Quadra','Saibro','Areia','Balizas']:group='05 · Esportes e lagos'
 else:group='06 · Circulação'
 if group not in groups:
  coll=bpy.data.collections.new(group);sc.collection.children.link(coll);groups[group]=coll
 for coll in list(obj.users_collection):coll.objects.unlink(obj)
 groups[group].objects.link(obj)
 if n.startswith("UCS_"):
  bm=bmesh.new();bm.from_mesh(obj.data);bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=0.0001);assert all(e.is_manifold for e in bm.edges);bm.to_mesh(obj.data);bm.free()
 if obj.get('name_pt'):obj.name=n+' · '+obj.get('name_pt')
 if n!='Relevo':
  for poly in obj.data.polygons:poly.use_smooth=False
 mat=obj.active_material
 if mat:
  bs=mat.node_tree.nodes.get('Principled BSDF')
  if bs:mat.diffuse_color=bs.inputs['Base Color'].default_value
print('Objetos',len(sc.objects),[(k,len(c.objects)) for k,c in groups.items()])
sc.unit_settings.system='METRIC'
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  space=area.spaces.active
  space.overlay.show_overlays=False
  space.clip_end=6000
  space.region_3d.view_distance=1320
  space.region_3d.view_location=(-140,-150,14)
  space.region_3d.view_rotation=mathutils.Euler((math.radians(49),0,math.radians(-18)),'XYZ').to_quaternion()
  space.region_3d.view_perspective='ORTHO'
  sh=space.shading;sh.type='SOLID';sh.color_type='MATERIAL';sh.show_cavity=True;sh.cavity_type='BOTH';sh.show_shadows=True
bpy.ops.object.select_all(action='DESELECT')
if os.path.isfile(path+'/LEIA-ME.txt'):bpy.data.texts.load(path+'/LEIA-ME.txt',internal=True)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=path+'/UCS.blend',compress=True)
