import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import cfg from './config.json'
import lines from './linhas.json'
const $=s=>document.getElementById(s), v=(...a)=>new T.Vector3(...a), scene=new T.Scene(),cam=new T.OrthographicCamera(-500,500,500,-500,1,5000),ui=$('probe')
let r
try{r=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true})}catch(e){ui.innerText='Ative WebGL 2 no navegador para ver o modelo.';throw e}
r.setPixelRatio(Math.min(2,devicePixelRatio))
r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;r.shadowMap.autoUpdate=false
$('stage').appendChild(r.domElement)
const ctrl=new OrbitControls(cam,r.domElement)
ctrl.maxPolarAngle=Math.PI*.47;ctrl.minPolarAngle=.0001;ctrl.minZoom=.55;ctrl.maxZoom=15;ctrl.zoomToCursor=true;ctrl.screenSpacePanning=true
const light=new T.DirectionalLight(0xfff9f2,1.88);light.position.set(-600,920,-400);light.castShadow=true;light.shadow.mapSize.set(2048,2048)
Object.assign(light.shadow.camera,{left:-850,right:850,top:850,bottom:-850,near:50,far:2300});light.shadow.camera.updateProjectionMatrix();light.shadow.bias=-.00027;light.shadow.normalBias=.24
scene.add(light,new T.HemisphereLight(0xf8fcff,0xd5e2e4,1.47))
let model,terrain,wire,contours,mode=0,marks=[],blocks=[],locked=false,hit,ptr,viewPlan=false,dirty=true
const edgeMat=new T.LineBasicMaterial({color:0x244546,transparent:true,opacity:.78}), ghost=new T.MeshBasicMaterial({color:0xf6faf8,opacity:.39,transparent:true,depthWrite:false,side:T.DoubleSide})
function makeTag(text,pos,limit=0){
 const tag=document.createElement('div');tag.className='tag';tag.innerText=text;$('labels').appendChild(tag);marks.push({tag,point:v(...pos),limit})
}
function paintAltitude(){
 const min=Math.floor(cfg.lo),max=Math.ceil(cfg.hi)
 const ticks=document.querySelectorAll('#ramp span')
 ;[min,Math.round((min+max)/2),max].forEach((val,i)=>ticks[i].textContent=val+' m')
 let colors=['#25798b','#7ab5a2','#ccd697','#e1b577','#af6051'].map(x=>new T.Color(x)),g=terrain.geometry,p=g.attributes.position,a=[]
 for(let i=0;i<p.count;i++){
  let k=T.MathUtils.clamp((p.getY(i)+800-min)/(max-min)*4,0,3.9999),j=Math.floor(k)
  a.push(...colors[j].clone().lerp(colors[j+1],k-j).toArray())
 }
 g.setAttribute('color',new T.Float32BufferAttribute(a,3))
}
const hyps=new T.MeshBasicMaterial({vertexColors:true}),blueprint=new T.MeshBasicMaterial({color:'#e2ece8'})
const active=el=>el.getAttribute('aria-pressed')==='true'
const check=(el,b)=>el.setAttribute('aria-pressed',b)
function switchMode(id){
 mode=id;$('trees').disabled=id===2;$('trees').style.opacity=id===2?'.35':'1';[...$('modes').children].forEach((el,k)=>check(el,k===id))
 clearHit();wire.visible=id===1
 terrain.material=[terrain.original,blueprint,hyps][id]
 model.children.forEach(obj=>{
  const g=cfg.meta[obj.name]?.group
  if(['Copas','Troncos','Bosques'].includes(g)){
   obj.visible=active($('trees'))&&(id===0||(id===1&&g==='Bosques'))
  }else if(g==='Edificacoes'){
   obj.material=id===0?obj.original:ghost;obj.castShadow=id===0;obj.children[1].visible=id===1
   obj.children[0].material.opacity=id===1?.98:.75
  }else if(g==='Base')obj.visible=id!==1
  else if(g!=='Relevo'&&g!=='Lagos'){obj.visible=id===0||['Vias','Acessos'].includes(g)||(id===1&&['Pista','Linhas','Esportes','Passarelas','Pieres','Praca','Fonte','Arquibancada','Mosaico','Convivencia','Tendas','Travessias','Patios','Rotatoria'].includes(g));if(g==='Acessos')obj.material.color.set(id===1?'#94a7a7':'#e1e6e1')}
 })
 $('ramp').hidden=id!==2;$('key').hidden=id===2||id===1
 $('stats').innerText=id===2?'Altitude do solo · EGM2008':cfg.area.toFixed(1).replace('.',',')+' ha  /  '+blocks.length+' volumes'
 r.shadowMap.needsUpdate=true;dirty=true
}
function fit(plan){
 const W=innerWidth,H=innerHeight,small=W<=870&&H>550
 viewPlan=plan;check($('plan'),plan)
 ctrl.target.set(0,15,0);cam.position.copy(ctrl.target).add(plan?v(0,1800,.2):v(-440,1150,1300));cam.zoom=1;ctrl.update();cam.updateMatrixWorld()
 let bound=new T.Box3(),p=terrain.geometry.attributes.position,tmp=v()
 for(let i=0;i<p.count;i+=2)bound.expandByPoint(tmp.fromBufferAttribute(p,i).applyMatrix4(cam.matrixWorldInverse))
 const dim=bound.getSize(v()),mid=bound.getCenter(v())
 let factor=Math.max(dim.x/(W*(small?.91:.82)),dim.y/(H*(small?.50:.70)))
 let offset=v(mid.x,mid.y+(small?-.026:.015)*H*factor/cam.zoom,0).applyQuaternion(cam.quaternion)
 ctrl.target.add(offset);cam.position.add(offset)
 Object.assign(cam,{left:-W*factor/2,right:W*factor/2,top:H*factor/2,bottom:-H*factor/2})
 cam.updateProjectionMatrix();ctrl.update();dirty=true
}
function redraw(){
 if(!dirty)return;dirty=false
 r.render(scene,cam)
 const W=innerWidth,H=innerHeight,az=ctrl.getAzimuthalAngle(),ppm=W*cam.zoom/(cam.right-cam.left)
 $('needle').style.transform='rotate('+Math.atan2(Math.sin(az),Math.cos(az)*Math.cos(ctrl.getPolarAngle()))+'rad)'
 let m=[200,100,50,25,10,5,2,1].find(x=>x*ppm<Math.min(W*.21,126))||1
 $('distance').innerText=m+' m';$('bar').style.width=m*ppm+'px'
 document.body.classList.toggle('detail',cam.zoom>1.15)
 const avoid=[$('modes'),$('brand')].map(el=>el.getBoundingClientRect())
 let taken=[],tools=$('tools').getBoundingClientRect()
 for(const {tag,point,limit} of marks){
  let u=point.clone().project(cam),x=(1+u.x)*W/2,y=(1-u.y)*H/2-20
  let half=tag.textContent.length*(W<=870?2.9:3.55)+10
  tag.hidden=avoid.some(b=>x+half>b.left-7&&x-half<b.right+7&&y>b.top-21&&y<b.bottom+35)||(x+half>tools.left-5&&x-half<tools.right+5&&y+20>tools.top&&y-25<tools.bottom)||!active($('tags'))||cam.zoom<limit||x<half||x>W-half-9||y<45||y>H-83||taken.some(([a,b,h])=>Math.abs(x-a)<half+h+6&&Math.abs(y-b)<36)
  if(!tag.hidden){taken.push([x,y,half]);tag.style.left=x+'px';tag.style.top=y+'px'}
 }
}
const hint=()=>innerWidth>870?'Arraste para girar  ·  Role para ampliar  ·  Clique para consultar':'Arraste para girar  ·  Toque para consultar'
function clearHit(){
 if(hit&&hit!==terrain)hit.children[0].material=edgeMat
 hit=null;locked=false;ui.innerText=hint();ui.className='';dirty=true
}
let ray=new T.Raycaster(),accent=new T.LineBasicMaterial({color:0xd15c27}),scheduled=false
function probe(e,pin=false){
 clearHit();ray.setFromCamera({x:e.clientX/innerWidth*2-1,y:1-e.clientY/innerHeight*2},cam)
 let sel=ray.intersectObjects(mode===2?[terrain]:[terrain,...blocks],false)[0];if(!sel)return
 hit=sel.object;locked=pin;let {x,y,z}=sel.point, f=(a,n=1)=>a.toFixed(n).replace('.',',')
 let m=cfg.meta[hit.name]
 let geo=(cfg.lat-z/110839).toFixed(5)+'°, '+(cfg.lon+x*cfg.step/cfg.sx).toFixed(5)+'°'
 if(hit!==terrain){hit.children[0].material=accent;ui.innerHTML='<b>'+m.name_pt+'</b><br>Solo central ≈ '+f(m.alt)+' m &nbsp;·&nbsp; Altura estimada '+m.height+' m'}
 else ui.innerHTML='<b>Altitude ≈ '+f(y+800)+' m</b><br>'+geo
 ui.className='live';dirty=true
}
function init(gltf){
 model=gltf.scene;scene.add(model)
 terrain=model.getObjectByName('Relevo')
 model.children.forEach(obj=>{
  const g=cfg.meta[obj.name]?.group
  obj.receiveShadow=true
  if(['Copas','Troncos','Bosques'].includes(g)){
   obj.visible=true
  }else if(g==='Edificacoes'){
   blocks.push(obj);obj.castShadow=true;obj.material.flatShading=true
   const edges=new T.LineSegments(new T.EdgesGeometry(obj.geometry,28),edgeMat)
   obj.add(edges)
  }
  if(['Telhados','Telhas','Platibandas','CoberturasLeste','Balizas','Coberturas','FaixasTelhado','Reitoria','Rotatoria','Base','Copas','Tendas','Convivencia','Passarelas','Arquibancada','Pieres'].includes(g))obj.material.flatShading=true
  if(['Telhados','Telhas','Platibandas','CoberturasLeste','Balizas','Coberturas','Reitoria','Rotatoria','Copas','Troncos','Passarelas','Convivencia','Tendas'].includes(g))obj.castShadow=true
  if(['Tendas','Convivencia','Passarelas','Pieres','Arquibancada'].includes(g)){
   obj.add(new T.LineSegments(new T.EdgesGeometry(obj.geometry,29),new T.LineBasicMaterial({color:0x234446,transparent:true,opacity:.42})))
  }
  if(['Relevo','Vias','Pista','Esportes','Estacionamentos','Lagos'].includes(g))obj.material.color.multiplyScalar(.81)
  if(g==='Lagos')obj.material.color.set('#3ea3b9')
  if(g==='Relevo')obj.material.color.set('#bfceb9')
  if(g==='Vias')obj.material.color.set('#798f93')
  if(g==='Acessos')obj.material.color.set('#e1e6e1')
  if(g==='Estacionamentos')obj.material.color.set('#9baba8')
  obj.original=obj.material
 })
 
 for(const b of blocks){
  const g=b.geometry,arr=[],q=new T.Vector3()
  const idx=g.index
  for(let i=0;i<idx.count;i+=3){
   const ps=[0,1,2].map(k=>v().fromBufferAttribute(g.attributes.position,idx.getX(i+k)))
   const pair=ps.filter(p=>p.y<b.userData.anchor[1]-.1)
   if(pair.length===2)for(let a of pair){a.y+=1.0;arr.push(a.x,a.y,a.z)}
  }
  const baseG=new T.BufferGeometry();baseG.setAttribute('position',new T.Float32BufferAttribute(arr,3))
  const foot=new T.LineSegments(baseG,new T.LineBasicMaterial({color:0x2c5251,opacity:.85,transparent:true,depthTest:false}));foot.renderOrder=5;b.add(foot);foot.visible=false
 }
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(lines.flat(),3))
 contours=new T.LineSegments(g,new T.LineBasicMaterial({color:0x2c5251,transparent:true,opacity:.65}));scene.add(contours)
 wire=new T.LineSegments(new T.WireframeGeometry(terrain.geometry),new T.LineBasicMaterial({color:0x285d60,transparent:true,opacity:.13}));wire.position.y=.07;scene.add(wire)
 paintAltitude()
 for(const [n,t,zoom] of [[48,'Hospital Geral',0],[43,'Bloco S',0],[22,'CETEC',0],[41,'Bloco A · Reitoria',0],[63,'Centro Clínico',0],[35,'Bloco B',1.3],[42,'Bloco Anatômico',1.35],[39,'Galpão Crioulo',1.35],[61,'EETCS',1.4],[64,'Bloco L',1.4],[51,'HG · Pavilhão norte',1.7]]){
   let a=cfg.meta['UCS_'+n].anchor.slice()
   if(n===22){a[0]-=11;a[2]+=10}
   if(n===35){a[0]+=5;a[2]-=14}
   makeTag(t,a,zoom)
 }
 // Os nomes seguem os IDs estáveis mesmo quando muda o uso atribuído ao volume.
 makeTag('Praça do Lago',cfg.lake)
 makeTag('Capela Ecumênica',cfg.chapel,1.55)
 for(const [id,name,limit] of [
  [72,'Clínica de Grandes Animais',0],[73,'IHV · Bloco 47/56',1.2],
  [21,'Bloco C',1.42],[12,'Biblioteca Central',0],[15,'UCS Teatro',0],[9,'Bloco J',0],
  [18,'Bloco D',0],[25,'Bloco 71',0],[23,'Bloco 70',1.45],[4,'Bloco F',1.38],
  [14,'Convivência',1.45],[1,'Bloco H',1.65],[3,'Bloco E',1.6],[26,'Academia',1.7],
  [19,'Bloco V',1.7],[29,'Veterinária · Bloco 46',1.25],[30,'IHV · Bloco 46',2.1],
  [68,'UCS Cinema',1.9],[24,'Bloco 58',1.75],[28,'Nexus Vet',1.6],[34,'Zoológico',1.55],
  [70,'Pavilhão leste · norte',1.5],[71,'Pavilhão leste · sul',1.8],[67,'Pavilhão',1.5],
  [17,'Restaurante Universitário',2.1],[16,'Decake',1.65],[69,'TecnoUCS · entorno',1.85]
 ])makeTag(name,cfg.meta['UCS_'+String(id).padStart(2,'0')].anchor,limit)
 makeTag('Espelho d’água',[(260-730)*cfg.sx,34,(488-536)*cfg.sy],2.05)
 makeTag('Píer',[(1238-730)*cfg.sx,-2,(708-536)*cfg.sy],2.05)
 makeTag('Central de Atendimento',cfg.meta.UCS_11.anchor,2.4)
 makeTag('Campo de futebol',[(1101-730)*cfg.sx,-1,(519-536)*cfg.sy],1.55)
 function size(){r.setSize(innerWidth,innerHeight);fit(viewPlan);clearHit()}
 addEventListener('resize',size);size()
 $('info').onclick=()=>$('about').showModal();$('close').onclick=()=>$('about').close();$('credits').textContent=cfg.credits
 $('home').onclick=()=>{clearHit();fit(false)}
 $('plan').onclick=()=>{clearHit();fit(!viewPlan)}
 $('trees').onclick=()=>{check($('trees'),!active($('trees')));switchMode(mode)}
 ;['tags','curves'].forEach(id=>$(id).onclick=()=>{check($(id),!active($(id)));contours.visible=active($('curves'));dirty=true})
 ;['plus','minus'].forEach((id,i)=>$(id).onclick=()=>{cam.zoom=T.MathUtils.clamp(cam.zoom*(i?.8:1.25),ctrl.minZoom,ctrl.maxZoom);cam.updateProjectionMatrix();dirty=true})
 ;[...$('modes').children].forEach((a,i)=>a.onclick=()=>switchMode(i))
 ctrl.addEventListener('change',()=>{dirty=true;if(viewPlan&&ctrl.getPolarAngle()>.01){viewPlan=false;check($('plan'),false)}})
 const el=r.domElement
 el.addEventListener('pointerdown',e=>{ptr=[e.clientX,e.clientY]})
 el.addEventListener('pointerup',e=>{if(ptr&&e.button===0&&Math.hypot(e.clientX-ptr[0],e.clientY-ptr[1])<4){if(locked)clearHit();else probe(e,true)}ptr=null})
 el.addEventListener('pointermove',e=>{if(!scheduled&&!e.buttons&&!locked&&e.pointerType==='mouse'){scheduled=true;requestAnimationFrame(()=>{scheduled=false;if(!locked&&!ptr)probe(e)})}})
 el.addEventListener('pointerleave',()=>{if(!locked)clearHit()})
 addEventListener('keydown',e=>{if(e.key==='Escape')clearHit()})
 switchMode(0);r.setAnimationLoop(redraw);window.ready3d=true
}
new GLTFLoader().parse(Uint8Array.from(atob('DATA_GLB'),c=>c.charCodeAt(0)).buffer,'',init,e=>{ui.innerText='Erro ao abrir o modelo';console.error(e)})
