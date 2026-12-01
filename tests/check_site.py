from pathlib import Path
import os, csv, threading, functools, http.server, shutil
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]; E=ROOT/'docs/evidence'; E.mkdir(exist_ok=True)
def load(page, scripts=True):
 page.goto("about:blank")
 html=(ROOT/'src/index.html').read_text()
 html=html.replace('<link rel="stylesheet" href="style.css">','<style>'+(ROOT/'src/style.css').read_text()+'</style>')
 for name in ['content.js','app.js']:
  html=html.replace(f'<script defer src="{name}"></script>', '')
 if scripts:
  html=html.replace('</body>','<script>'+(ROOT/'src/content.js').read_text()+'</script><script>'+(ROOT/'src/app.js').read_text()+'</script></body>')
 page.set_content(html,wait_until='load')
rows=[]
def test(id,ac,cat,steps,expected,fn,fix=''):
 try: actual=fn(); result='PASS'
 except Exception as e: actual=str(e)[:600]; result='FAIL'
 path='';
 if id!='T-18':
  path=f'docs/evidence/{id.lower()}.png'; page.screenshot(path=str(ROOT/path),full_page=True)
 rows.append([id,ac,cat,steps,expected,actual,result,'2026-12-01',path,fix]); print(id,result,actual)
 return result
with sync_playwright() as p:
 exe=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium') or shutil.which('google-chrome')
 browser=p.chromium.launch(executable_path=exe,headless=True,args=['--no-sandbox']); print('Chromium',browser.version)
 page=browser.new_page(viewport={'width':1440,'height':900}); errors=[]; page.on('pageerror',lambda e:errors.append(str(e))); responses=[]; page.on('response',lambda r:responses.append((r.url,r.status))); load(page)
 def lang(code,heading):
  page.get_by_test_id('lang-'+code).click(); assert page.locator('html').get_attribute('lang')==code; assert page.locator('h1').inner_text()==heading; assert page.get_by_test_id('lang-'+code).get_attribute('aria-pressed')=='true'; assert page.evaluate('document.title===PORTFOLIO_CONTENT[document.documentElement.lang].title && document.querySelector(\'meta[name="description"]\').content===PORTFOLIO_CONTENT[document.documentElement.lang].description'); assert page.evaluate('Array.from(document.querySelectorAll("[data-i18n]")).every(e=>e.textContent===PORTFOLIO_CONTENT[document.documentElement.lang][e.dataset.i18n])'); return f'{code}: translated keys, heading, metadata and selection match'
 test('T-01','AC-01','language','Click KK','All essential KK strings; html lang kk',lambda:lang('kk','Жоба жасап үйренемін.'))
 test('T-02','AC-01','language','Click RU','All essential RU strings; html lang ru',lambda:lang('ru','Учусь, создавая проекты.'))
 test('T-03','AC-01','language','Click EN','All essential EN strings; html lang en',lambda:lang('en','Learning by building.'))
 def nav():
  assert page.locator('[data-section]').count()==8
  links=page.locator('a[href^="#"]').all();
  for a in links:
   target=a.get_attribute('href'); assert page.locator(target).count()==1
   if a.is_visible() and a.get_attribute('class')!='skip': a.click(); assert page.evaluate('location.hash')==target
  return 'All internal anchors resolve; visible navigation links activated'
 test('T-04','AC-02','navigation','Activate internal links and count sections','All eight sections; all targets resolve',nav,'Added privacy to header navigation')
 def projects():
  assert page.locator('#projects article').count()==2; assert page.locator('#subjects li').count()==4; assert all(x.startswith('https://github.com/mrglnnn/') for x in page.locator('#projects a').evaluate_all('(es)=>es.map(e=>e.href)')); return '2 project cards, 4 learning topics, expected HTTPS project URLs'
 test('T-05','AC-03','content','Inspect subjects and project links','Descriptions and GitHub links present',projects)
 def mobile(code):
  page.set_viewport_size({'width':375,'height':812}); load(page); page.get_by_test_id('lang-'+code).click(); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'); assert page.locator('[data-section]').count()==8; return f'{code}: width {page.evaluate("document.documentElement.scrollWidth")} px; no horizontal overflow'
 for i,code in enumerate(['en','ru','kk'],6): test(f'T-{i:02}','AC-04','responsive',f'Open at 375 px; choose {code}','No horizontal scroll',lambda c=code:mobile(c))
 def keyboard():
  page.set_viewport_size({'width':1440,'height':900}); load(page); page.keyboard.press('Tab'); assert page.locator('.skip').evaluate('(e)=>e===document.activeElement'); page.keyboard.press('Tab'); page.keyboard.press('Tab'); assert page.get_by_test_id('lang-kk').evaluate('(e)=>e===document.activeElement && getComputedStyle(e).outlineStyle!=="none"'); page.keyboard.press('Enter'); assert page.locator('html').get_attribute('lang')=='kk'; return 'Tab focus and Enter language switching work'
 test('T-09','AC-05','accessibility','Tab from skip link to KK; press Enter','Visible keyboard focus and language changed',keyboard)
 def privacy():
  page.get_by_test_id('lang-en').click(); text=page.locator('body').inner_text(); assert '24B030980' not in text; assert page.locator('#contact a').get_attribute('href')=='https://github.com/mrglnnn'; assert 'does not collect visitor information' in page.locator('#privacy').inner_text(); return 'GitHub contact and privacy statement; no student ID in rendered text'
 test('T-10','AC-06','privacy','Inspect contact, privacy and rendered page','Professional contact; no private identifier',privacy)
 def fallback():
  ctx=browser.new_context(java_script_enabled=False,viewport={'width':1100,'height':800}); q=ctx.new_page(); load(q,False); assert q.locator('noscript').is_visible(); assert q.get_by_test_id('lang-kk').is_disabled(); assert q.locator('#contact a').get_attribute('href')=='https://github.com/mrglnnn'; assert q.locator('html').get_attribute('lang')=='en'; q.screenshot(path=str(E/'fallback.png'),full_page=True); ctx.close(); return 'English fallback and contact visible; language controls disabled without JavaScript'
 test('T-11','AC-07','failure','Disable scripts; open page','English fallback, contact and disabled language controls',fallback,'Disable language buttons until controller initializes')
 def assets():
  load(page); assert not errors,errors; assert page.evaluate('typeof PORTFOLIO_CONTENT === "object" && typeof setLanguage === "function"'); assert page.locator('style').evaluate('(e)=>!!e.sheet'); return 'HTML, CSS and JS executed via inline local-source harness; no JavaScript exceptions'
 test('T-12','','runtime','Load exact local source via inline harness and inspect errors','Essential local files load, no errors',assets)
 def inject():
  old=page.locator('html').get_attribute('lang'); assert page.evaluate('setLanguage("<img src=x onerror=alert(1)>")') is False; assert page.locator('html').get_attribute('lang')==old; assert page.locator('img').count()==0; return 'Unknown language rejected; no markup injected'
 test('T-13','','security','Call controller with HTML-like unknown language','Rejected, document unchanged',inject)
 def meta():
  assert page.locator('meta[charset]').get_attribute('charset').lower()=='utf-8'; assert page.locator('meta[name=viewport]').count()==1; assert page.locator('main').count()==1; assert page.locator('h1').count()==1; assert page.evaluate('Array.from(document.images).every(i=>i.hasAttribute("alt"))'); return 'UTF-8, viewport, landmarks and image-alt rule satisfied (no images)'
 test('T-14','','accessibility','Inspect semantic markup and metadata','Required markup present',meta)
 def links():
  assert page.evaluate('Array.from(document.querySelectorAll("a[href]")).every(a=>a.getAttribute("href").startsWith("#")||a.getAttribute("href").startsWith("https://"))'); assert page.locator('form').count()==0; return 'All external hrefs HTTPS; no form by design; remote availability not tested'
 test('T-15','','security','Inspect link schemes and forms','No insecure links; no form',links)
 def repeat():
  for c in ['kk','ru','en','kk','en']: page.get_by_test_id('lang-'+c).click(); assert page.locator('html').get_attribute('lang')==c
  assert page.locator('[data-section]').count()==8; return 'Five repeated switches, stable sections'
 test('T-16','AC-01','repeat','Switch KK/RU/EN/KK/EN','Correct state without duplicated sections',repeat)
 def completeness():
  assert page.evaluate('Object.values(PORTFOLIO_CONTENT).every(d=>Object.keys(d).length===Object.keys(PORTFOLIO_CONTENT.en).length && Object.keys(PORTFOLIO_CONTENT.en).every(k=>typeof d[k]==="string" && d[k].trim()))'); return 'Every dictionary key exists and is nonempty; linguistic review pending'
 test('T-17','','translation','Compare translation dictionary keys','Complete keys in all 3 languages',completeness)
 def deployed(): raise AssertionError('Not executed: no InfinityFree HTTPS URL supplied')
 test('T-18','AC-08','deployment','Open hosted HTTPS URL in three languages','Hosted site and assets verified',deployed)
 # Dedicated overview screenshots at readable viewport.
 load(page); page.screenshot(path=str(E/'desktop.png')); page.set_viewport_size({'width':375,'height':812}); page.get_by_test_id('lang-kk').click(); page.screenshot(path=str(E/'mobile-kk.png')); browser.close()
with (ROOT/'docs/tests.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.writer(f); w.writerow(['test_id','ac_id','category','steps','expected','actual','result','date','evidence','fix']); w.writerows(rows)
print('TOTAL',sum(x[6]=='PASS' for x in rows),'PASS',sum(x[6]=='FAIL' for x in rows),'FAIL (includes blocked deployment gate)')
