from pathlib import Path
from playwright.sync_api import sync_playwright
import json, os
root=Path(__file__).resolve().parents[1]
html=(root/'GridSignal.html').read_text()

def norm(t):return t.replace('\u202f',' ').replace('\u00a0',' ')
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'])
    for width,height in [(1440,900),(1280,800),(768,1024),(390,844),(320,800),(720,450)]:
        page=browser.new_page(viewport={'width':width,'height':height},accept_downloads=True,reduced_motion='reduce')
        errors=[]; requests=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url))
        page.set_content(html, wait_until='load')
        assert 'Nytt energianslag trengs' in page.locator('#decision').inner_text()
        assert '3MW' in page.locator('#heroVisual').inner_text().replace(' ','') and '5MW' in page.locator('#heroVisual').inner_text().replace(' ','')
        assert 'Ikke innlest' in page.locator('#heroVisual').inner_text()
        assert page.locator('#approve').is_disabled();assert page.locator('#export').is_disabled()
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert page.evaluate("getComputedStyle(document.querySelector('.flow-path')).animationName === 'none'")
        page.screenshot(path=str(root/f'assets/after-{width}.png'))
        # source drawer keyboard/return focus
        page.locator('#inspectSelected').focus();page.keyboard.press('Enter');assert page.locator('#evidenceDialog').is_visible();assert '5 MW' in page.locator('#detail').inner_text();assert page.evaluate("document.activeElement.id === 'closeEvidence'")
        if width==1440:page.screenshot(path=str(root/'assets/evidence.png'))
        page.keyboard.press('Escape');assert not page.locator('#evidenceDialog').is_visible();page.wait_for_function("document.activeElement.id === 'inspectSelected'")
        page.locator('#next').focus();page.keyboard.press('Enter');assert '12,8 GWh' in page.locator('#decision').inner_text();assert '12,8 GWh' in page.locator('#heroVisual').inner_text()
        page.locator('#next').click();assert 'Samme prosjekt' in page.locator('#decision').inner_text();assert 'ca. 13 GWh' in page.locator('#heroVisual').inner_text()
        assert page.locator('#next').is_disabled();assert page.locator('#jumpReview').is_visible();assert page.locator('#approve').is_disabled();assert 'Avrundet støtte' in page.locator('#register').inner_text();assert page.evaluate('document.activeElement.id')=='jumpReview'
        if width==1440:page.screenshot(path=str(root/'assets/reconciled.png'))
        page.locator('#comparisons summary').click();assert '66,7' in page.locator('#chart').inner_text()
        page.locator('#scenario summary').click();assert '4 000' in norm(page.locator('#scenarioResult').inner_text())
        page.locator('#hoursRange').focus();page.keyboard.press('ArrowRight');assert page.locator('#hours').input_value()=='5';assert '5 000' in norm(page.locator('#scenarioResult').inner_text())
        page.locator('#hours').fill('2');page.locator('#price').fill('-100');assert '−400' in page.locator('#scenarioResult').inner_text() or '-400' in page.locator('#scenarioResult').inner_text();assert page.locator('#priceRange').input_value()=='-100'
        page.locator('#hours').fill('');assert 'gyldige' in page.locator('#scenarioResult').inner_text();page.locator('#hours').fill('4');page.locator('#price').fill('500')
        page.locator('#openLab').click();assert page.locator('#validation').evaluate('(e)=>e.open');page.locator('#bad').click();assert 'Avvist' in page.locator('#verifyResult').inner_text();page.locator('#good').click();assert 'Bestått' in page.locator('#verifyResult').inner_text()
        page.locator('#candidate').fill('{');page.locator('#verify').click();assert 'Ugyldig JSON' in page.locator('#verifyResult').inner_text()
        page.locator('#sandbox summary').click();page.locator('#raw').fill('3 MW og 0,005 GW');page.locator('#scan').click();assert '2 kandidater' in page.locator('#scanResult').inner_text();page.locator('#raw').fill('Ingen tall');page.locator('#scan').click();assert 'Ingen støttede' in page.locator('#scanResult').inner_text();page.locator('#useSample').click();assert 'kandidater' in page.locator('#scanResult').inner_text()
        page.locator('#closeEvidence').click();page.wait_for_function("document.activeElement.id === 'openLab'")
        page.locator('#jumpReview').click();assert page.evaluate('document.activeElement.id')=='reason'
        page.locator('#reason').fill('Planverdier, ikke faktisk drift.');page.locator('#approve').click();assert page.locator('#export').is_enabled()
        with page.expect_download() as dl:page.locator('#export').click()
        payload=json.loads(Path(dl.value.path()).read_text());assert payload['register']['documents']==4 and payload['reason']=='Planverdier, ikke faktisk drift.';assert len(payload['register']['rows'])==4;assert len(payload['sources'])==4
        page.locator('#reason').fill('Ny vurdering');assert page.locator('#export').is_disabled()
        page.locator('#reset').click();assert 'Nytt energianslag trengs' in page.locator('#decision').inner_text();assert page.locator('#reason').input_value()==''
        page.locator('#caseSelect').select_option('portfolio');assert '5' in page.locator('#heroVisual').inner_text();page.locator('#next').click();assert 'To ulike referansegrunnlag' in page.locator('#decision').inner_text();assert '923 GWh' in page.locator('#heroVisual').inner_text();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        if width==390:page.screenshot(path=str(root/'assets/portfolio-mobile.png'))
        page.locator('#caseSelect').select_option('contract');assert 'Kontraktsvolum' in page.locator('#decision').inner_text();assert '525' in page.locator('#heroVisual').inner_text();assert 'Ikke oppgitt i kilden' in page.locator('#heroVisual').inner_text();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        page.locator('#method').click();assert page.locator('#dialog').is_visible();assert page.locator('#methodbody a').count()==7;page.keyboard.press('Escape');assert not page.locator('#dialog').is_visible();page.wait_for_function("document.activeElement.id === 'method'")
        fresh=browser.new_page(viewport={'width':width,'height':height});fresh.set_content(html,wait_until='load');assert 'Nytt energianslag trengs' in fresh.locator('#decision').inner_text();fresh.close();assert not errors,errors;assert not requests,requests
        print(f'PASS {width}x{height} — complete workflow, evidence focus, range controls, invalid input, model validation, scan, export, reset, cases, no requests/errors/overflow, reduced motion',flush=True)
        page.close()
    browser.close()
