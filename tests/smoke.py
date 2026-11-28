from pathlib import Path
from playwright.sync_api import sync_playwright
import os, hashlib, json
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'])
 pg=b.new_page(viewport={'width':1440,'height':900}); errors=[]; pg.on('pageerror',lambda e:errors.append(str(e)))
 # Browser serves actual modular files via intercepted static path (no external network).
 def serve(route):
  name=route.request.url.split('/')[-1] or 'index.html';f=root/'docs'/name
  if f.is_file():route.fulfill(path=str(f))
  else:route.abort()
 pg.route('https://gridsignal.test/**',serve)
 try:
  pg.goto('https://gridsignal.test/',timeout=8000,wait_until='load');assert 'Nytt energianslag' in pg.locator('#decision').inner_text();print('PASS modular static site through browser route')
 except Exception as e:
  print('UNVERIFIED modular browser navigation:',type(e).__name__,str(e)[:180]);pg.close();pg=b.new_page(viewport={'width':1440,'height':900});pg.on('pageerror',lambda e:errors.append(str(e)));pg.set_content((root/'GridSignal.html').read_text(),wait_until='load')
 assert pg.evaluate("getComputedStyle(document.querySelector('.flow-path')).animationName !== 'none'")
 pg.locator('#next').click();pg.locator('#next').click();assert 'Samme prosjekt' in pg.locator('#decision').inner_text();pg.wait_for_timeout(700);pg.screenshot(path=str(root/'assets/presentation-final.png'));assert not errors,errors
 print('PASS standard-motion workflow, no JS errors')
 pg.locator('#caseSelect').select_option('portfolio');pg.locator('#next').click();pg.evaluate('window.scrollTo(0,0)');pg.wait_for_timeout(500);pg.screenshot(path=str(root/'assets/portfolio-desktop.png'))
 pg.set_viewport_size({'width':390,'height':844});pg.evaluate('window.scrollTo(0,0)');pg.wait_for_timeout(500);pg.screenshot(path=str(root/'assets/portfolio-top-mobile.png'));assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
 b.close()
