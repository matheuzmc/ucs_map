from pathlib import Path
from shutil import which
output=Path("../../UCS-detalhada")
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=which('chromium'),args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
 p=b.new_page(viewport={'width':1480,'height':940},device_scale_factor=1)
 errors=[]
 p.on("pageerror",lambda e:errors.append(str(e)))
 p.on('console',lambda msg:print(msg.text[:300],flush=True))
 p.set_content(open('../../UCS-detalhada/UCS-3D.html').read())
 p.wait_for_function('window.ready3d',timeout=30000)
 assert not p.locator('#zones,#sat,a[href*="google.com/maps"]').count()
 def save(n):
  p.wait_for_timeout(450)
  p.screenshot(path=str(output/(n+'.png')))
 assert '78' in p.locator('#stats').inner_text()
 trees=p.locator('#trees')
 trees.click()
 assert trees.get_attribute('aria-pressed')=='false'

 trees.click()
 assert trees.get_attribute('aria-pressed')=='true'
 p.mouse.move(0,0)
 p.get_by_text('Maquete',exact=True).click();save('Maquete')
 p.get_by_text('Esqueleto',exact=True).click();save('Esqueleto')
 p.get_by_text('Altitude',exact=True).click();p.locator('#plan').click();save('Altitude');assert trees.is_disabled()
 assert p.locator('#ramp span').all_inner_texts()==['777 m','807 m','836 m']
 p.mouse.click(730,470);print(p.locator('#probe').inner_text())
 p.locator('#home').click();p.get_by_text('Maquete',exact=True).click()
 p.mouse.move(0,0);p.set_viewport_size(dict(width=390,height=844))
 p.wait_for_function("document.querySelector('canvas').clientWidth===390")
 assert p.locator('canvas').bounding_box()['width']==390
 # Exporta os detalhes com a mesma câmera da maquete, sem controles extras.
 p.set_viewport_size(dict(width=1480,height=940))
 p.wait_for_function("document.querySelector('canvas').clientWidth===1480")
 p.mouse.move(0,0)
 for name,x,y,zoom in [('Praca-central',715,410,5),('Hospital-Geral',300,423,4),('CETEC-Bloco-S',1140,651,4),('Grandes-Animais',1230,301,6),('Lagos-e-pista',1110,385,4),('Pavilhoes',1064,242,5),('Estacionamento-sul',918,478,6)]:
  p.locator('#home').click()
  p.mouse.move(x,y)
  p.mouse.down(button='right')
  p.mouse.move(740,470,steps=4)
  p.mouse.up(button='right')
  p.locator('#plus').click(click_count=zoom)
  p.mouse.move(0,0)
  save(name)
  if name=='Grandes-Animais':
   for label,expected in [('Clínica de Grandes Animais','Clínica Veterinária'),('IHV · Bloco 47/56','Instituto Hospitalar Veterinário')]:
    tag=p.get_by_text(label,exact=True).bounding_box()
    assert tag,label
    p.mouse.click(tag['x']+tag['width']/2,tag['y']+tag['height']+30)
    assert expected in p.locator('#probe').inner_text(),p.locator('#probe').inner_text()
    p.keyboard.press('Escape')
 assert not errors,errors
 b.close()
