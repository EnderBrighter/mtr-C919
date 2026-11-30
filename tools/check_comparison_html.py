from pathlib import Path
from playwright.sync_api import sync_playwright
import json
R=Path(__file__).resolve().parents[1];errors=[]
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',headless=True)
 page=browser.new_page(viewport={'width':1450,'height':1100},device_scale_factor=1)
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto((R/'comparison/c919-comparison.html').as_uri());page.wait_for_load_state('load')
 keys=page.locator('#choice option').evaluate_all('(els)=>els.map(x=>x.value)');assert len(keys)==13;assert 'csn_new' not in keys
 for key in keys:
  page.select_option('#choice',key);page.wait_for_function('Array.from(document.querySelectorAll(".stage img")).every(i=>i.complete&&i.naturalWidth>0)')
  assert page.evaluate('document.documentElement.scrollWidth<=window.innerWidth'),key
 page.select_option('#choice','comac_express');assert page.locator('#rightStage img').count()==1;assert '民航事儿' in page.locator('#rightCaption').inner_text()
 page.select_option('#choice','csn_gba');page.locator('#leftStage img').click();assert page.locator('#zoom').evaluate('(x)=>x.open');page.locator('#closeZoom').click()
 before=page.locator('#rightStage img').get_attribute('src');page.locator('#rightNext').click();assert before!=page.locator('#rightStage img').get_attribute('src')
 page.screenshot(path=str(R/'comparison/comparison-desktop.png'),full_page=False)
 page.select_option('#filter','demo');assert page.locator('#choice option').count()==2
 page.select_option('#filter','other');assert page.locator('#choice option').count()==5;assert not page.locator('#leftStage img').count()
 page.select_option('#filter','all');page.fill('#search','B001J');assert page.locator('#choice option').count()==2
 page.fill('#search','');page.select_option('#choice','cea');page.set_viewport_size({'width':390,'height':844})
 assert page.evaluate('document.documentElement.scrollWidth<=window.innerWidth')
 page.screenshot(path=str(R/'comparison/comparison-mobile.png'),full_page=True)
 assert not errors,errors
 report={'status':'PASS','tested_entries':len(keys),'embedded_images_loaded':True,'tested':'Desktop/mobile layout; selection; missing-reference labels; DEMO filter; unbuilt states; B001J search; image gallery; zoom dialog','browser':'Headless Microsoft Edge','javascript_errors':errors}
 (R/'comparison/validation.json').write_text(json.dumps(report,indent=2),encoding='utf8');print(report)
 page.set_viewport_size({'width':1450,'height':1100})
 page.goto((R/'comparison/c919-drawing-audit.html').as_uri());page.wait_for_load_state('load')
 assert page.locator('figure img').count()==6
 page.wait_for_function('Array.from(document.querySelectorAll("figure img")).every(i=>i.complete&&i.naturalWidth>0)')
 page.locator('figure img').first.click();assert page.locator('#zoom').evaluate('(e)=>e.open');page.locator('#zoom button').click()
 assert page.evaluate('document.documentElement.scrollWidth<=window.innerWidth')
 page.screenshot(path=str(R/'comparison/drawing-audit-desktop.png'),full_page=False)
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=window.innerWidth')
 assert not errors,errors
 (R/'comparison/drawing-audit-validation.json').write_text(json.dumps({'status':'PASS','embedded_overlay_images':6,'zoom':'PASS','desktop_mobile_layout':'PASS','javascript_errors':errors},indent=2),encoding='utf8')
 browser.close()
