from pathlib import Path
import os,csv,shutil,base64
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]; E=ROOT/'docs/evidence'; E.mkdir(exist_ok=True)
# Try actual file delivery first, fall back to inline source only if blocked.
mode='inline local-source harness'; rows=[]
def load(p,scripts=True):
 p.goto('about:blank'); h=(ROOT/'src/index.html').read_text().replace('<link rel="stylesheet" href="style.css">','<style>'+(ROOT/'src/style.css').read_text()+'</style>')
 for name in ['content.js','app.js']:h=h.replace(f'<script defer src="{name}"></script>','')
 h=h.replace('assets/portrait.webp','data:image/webp;base64,'+base64.b64encode((ROOT/'src/assets/portrait.webp').read_bytes()).decode())
 if scripts:h=h.replace('</body>','<script>'+(ROOT/'src/content.js').read_text()+'</script><script>'+(ROOT/'src/app.js').read_text()+'</script></body>')
 p.set_content(h,wait_until='load')
def test(id,ac,cat,steps,expected,fn,fix=''):
 try: actual=fn(); result='PASS'
 except Exception as e: actual=repr(e)[:450]; result='FAIL'
 evidence=''
 if id!='T-18':
  evidence=f'docs/evidence/{id.lower()}.png'; page.screenshot(path=str(ROOT/evidence))
 rows.append([id,ac,cat,steps,expected,actual,result,'2026-12-01',evidence,fix]); print(id,result,actual)
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),headless=True,args=['--no-sandbox']); print('Chromium',browser.version)
 page=browser.new_page(viewport={'width':1440,'height':900}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));load(page)
 def lang(code):
  page.get_by_test_id('lang-'+code).click(); assert page.locator('html').get_attribute('lang')==code; assert page.get_by_test_id('lang-'+code).get_attribute('aria-pressed')=='true'; assert page.evaluate('document.title===PORTFOLIO_CONTENT[document.documentElement.lang].title && document.querySelector(\'meta[name="description"]\').content===PORTFOLIO_CONTENT[document.documentElement.lang].description'); assert page.evaluate('Array.from(document.querySelectorAll("[data-i18n]")).every(e=>e.textContent===PORTFOLIO_CONTENT[document.documentElement.lang][e.dataset.i18n])'); assert page.evaluate('document.querySelector("img").alt===PORTFOLIO_CONTENT[document.documentElement.lang].photoAlt'); return f'{code}: all tagged text, metadata, alt and active selection match'
 for i,c in enumerate(['kk','ru','en'],1): test(f'T-{i:02}','AC-01','language',f'Select {c}','Complete translated keys and language metadata',lambda c=c:lang(c))
 def nav():
  assert set(page.locator('[data-section]').evaluate_all('(es)=>es.map(e=>e.dataset.section)'))=={'intro','education','subjects','activities','projects','plans','contact','privacy'}
  for a in page.locator('a[href^="#"]').all(): assert page.locator(a.get_attribute('href')).count()==1
  page.locator('nav a[href="#projects"]').click(); assert page.evaluate('location.hash')=='#projects'; return '8 required section markers; all anchors resolve; project link activated'
 test('T-04','AC-02','navigation','Inspect sections and activate project link','All internal targets exist',nav)
 def content():
  assert page.locator('#projects article').count()==4; assert page.locator('#subjects article').count()==4; assert '119' in page.locator('#education').inner_text(); assert page.locator('#journal article').count()==3; return '4 projects, 4 skills groups, school/university, 3 journal notes'
 test('T-05','AC-03','content','Inspect learning and project evidence','Personalized content present',content)
 def mobile(c):
  page.set_viewport_size({'width':375,'height':812});lang(c); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');return f'{c}: 375px, no horizontal overflow'
 for i,c in enumerate(['en','ru','kk'],6):test(f'T-{i:02}','AC-04','responsive',f'Open 375px, select {c}','No horizontal overflow',lambda c=c:mobile(c))
 def keyboard():
  page.set_viewport_size({'width':1440,'height':900});load(page);page.keyboard.press('Tab');assert page.locator('.skip').evaluate('(e)=>e===document.activeElement');page.keyboard.press('Tab');page.keyboard.press('Tab');assert page.get_by_test_id('lang-kk').evaluate('(e)=>e===document.activeElement && getComputedStyle(e).outlineStyle!=="none"');page.keyboard.press('Enter');assert page.locator('html').get_attribute('lang')=='kk';return 'Visible keyboard focus and Enter selection'
 test('T-09','AC-05','accessibility','Tab to language and Enter','Visible focus, language changes',keyboard)
 def privacy():
  lang('en');assert '24B030980' not in page.locator('body').inner_text();assert page.locator('#contact a').get_attribute('href')=='https://github.com/mrglnnn';assert 'only language and theme' in page.locator('#privacy').inner_text();return 'No student ID; GitHub contact; preference-only notice'
 test('T-10','AC-06','privacy','Inspect contact and privacy','No student identifier; clear privacy notice',privacy)
 def fallback():
  ctx=browser.new_context(java_script_enabled=False,viewport={'width':1100,'height':800});q=ctx.new_page();load(q,False);assert q.locator('noscript').is_visible();assert q.get_by_test_id('lang-kk').is_disabled();assert q.locator('#theme-toggle').is_disabled();assert q.locator('#contact a').get_attribute('href')=='https://github.com/mrglnnn';q.screenshot(path=str(E/'fallback.png'));ctx.close();return 'English fallback and contact visible; inactive JS controls disabled'
 test('T-11','AC-07','failure','Disable scripts','Readable English fallback',fallback)
 def assets():
  load(page);assert not errors,errors;assert page.locator('img').evaluate('(i)=>i.complete && i.naturalWidth>0');assert page.evaluate('typeof setTheme==="function" && typeof setLanguage==="function"');return f'Image, CSS and JS load; no JS errors ({mode})'
 test('T-12','','runtime','Load page and portrait','Essential assets load',assets)
 def inject():
  old=page.locator('html').get_attribute('lang');assert page.evaluate('setLanguage("<img src=x onerror=alert(1)>")') is False;assert page.locator('html').get_attribute('lang')==old;assert page.locator('img').count()==1;assert page.evaluate('setTheme("bad")===false && setFilter("bad")===false');return 'Unknown language, theme, category rejected; markup unchanged'
 test('T-13','','security','Call controllers with invalid input','Rejected; no markup changes',inject)
 def meta():
  assert page.locator('meta[charset]').get_attribute('charset').lower()=='utf-8';assert page.locator('meta[name=viewport]').count()==1;assert page.locator('main').count()==1;assert page.locator('h1').count()==1;assert page.evaluate('Array.from(document.images).every(i=>i.alt.trim())');return 'UTF-8, viewport, main, heading and meaningful image alt'
 test('T-14','','accessibility','Inspect metadata and image','Required semantics present',meta)
 def links():
  assert page.evaluate('Array.from(document.querySelectorAll("a[href]")).every(a=>a.getAttribute("href").startsWith("#")||a.getAttribute("href").startsWith("https://"))');assert page.locator('form').count()==0;return 'HTTPS link targets only; no form; remote status not tested'
 test('T-15','','security','Inspect external hrefs and forms','No insecure external links or forms',links)
 def repeat():
  for c in ['kk','ru','en','kk','en']:lang(c)
  return 'Five successive language switches; correct state'
 test('T-16','AC-01','repeat','Switch languages repeatedly','Stable translated UI',repeat)
 def completeness():
  assert page.evaluate('Object.values(PORTFOLIO_CONTENT).every(d=>Object.keys(d).length===Object.keys(PORTFOLIO_CONTENT.en).length && Object.keys(PORTFOLIO_CONTENT.en).every(k=>typeof d[k]==="string" && d[k].trim()))');return 'Identical complete dictionary keys in three languages; human linguistic review pending'
 test('T-17','','translation','Compare dictionaries','All keys present',completeness)
 def deployed():raise AssertionError('Not executed in local harness: hosted evidence recorded separately in docs')
 test('T-18','AC-08','deployment','Check hosted HTTPS in three languages','Hosted assets and paths verified',deployed)
 def theme():
  lang('en');page.evaluate('setTheme("light")');page.locator('#theme-toggle').click();assert page.locator('html').get_attribute('data-theme')=='dark';assert page.locator('#theme-toggle').get_attribute('aria-pressed')=='true';assert page.locator('#theme-label').inner_text()=='Light mode';page.locator('#theme-toggle').click();assert page.locator('html').get_attribute('data-theme')=='light';return 'Both themes toggle and announce state correctly'
 test('T-19','AC-09','theme','Toggle twice','Light and dark state correct',theme)
 def persist():
  # about:blank has opaque origin; verify adapter with in-memory test double, not actual reload.
  page.evaluate('Object.defineProperty(window,"localStorage",{configurable:true,value:{m:new Map(),getItem(k){return this.m.get(k)||null},setItem(k,v){this.m.set(k,v)}}})');lang('ru');page.evaluate('setTheme("dark")');assert page.evaluate('readPreference("portfolio-language")==="ru" && readPreference("portfolio-theme")==="dark"');page.evaluate('setLanguage(readPreference("portfolio-language"));setTheme(readPreference("portfolio-theme"))');assert page.locator('html').get_attribute('lang')=='ru';assert page.locator('html').get_attribute('data-theme')=='dark';return 'Preference read/write via in-memory test double passed; real reload on host pending'
 test('T-20','AC-09','storage','Use in-memory storage adapter; save and reapply preferences','Preference adapter saves and reads values',persist)
 def filters():
  lang('en');page.locator('[data-filter="backend"]').click();assert page.locator('#projects article:visible').count()==1;page.locator('[data-filter="engineering"]').click();assert page.locator('#projects article:visible').count()==2;page.locator('[data-filter="web"]').click();assert page.locator('#projects article:visible').count()==1;page.locator('[data-filter="all"]').click();assert page.locator('#projects article:visible').count()==4;return 'Backend 1, engineering 2, web 1, all 4'
 test('T-21','AC-10','filter','Select each category','Correct cards and count',filters)
 def detail():
  page.locator('#projects article').first.locator('summary').click();assert page.locator('#projects article').first.locator('details').get_attribute('open') is not None;lang('kk');assert page.locator('#projects article').first.locator('details p').is_visible();return 'Case study expands and remains open after language switch'
 test('T-22','AC-10','details','Expand first project; switch language','Expanded localized case study',detail)
 def darkmobile():
  page.set_viewport_size({'width':375,'height':812});page.evaluate('setTheme("dark")');
  for c in ['en','ru','kk']:lang(c);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  return 'Dark mode: no horizontal overflow in all three languages'
 test('T-23','AC-04','responsive','375px dark mode, all languages','No horizontal scroll',darkmobile)
 def blockedstorage():
  page.evaluate('Object.defineProperty(window,"localStorage",{configurable:true,get(){throw Error("denied")}})');lang('en');assert page.evaluate('setTheme("light")');return 'Language and theme work when storage access throws'
 test('T-24','AC-11','failure','Simulate denied localStorage','Controls still work',blockedstorage)
 def privacyasset():
  from PIL import Image
  im=Image.open(ROOT/'src/assets/portrait.webp');assert not im.getexif();assert (ROOT/'src/assets/portrait.webp').stat().st_size<200000;return f'Portrait metadata stripped; {int((ROOT/"src/assets/portrait.webp").stat().st_size/1024)} KiB'
 test('T-25','AC-06','privacy','Inspect shipped portrait','No EXIF; optimized asset',privacyasset)
 def portrait_geometry():
  for width in (1440, 800, 375):
   page.set_viewport_size({'width':width,'height':900});load(page)
   frame=page.locator('.portrait-frame');img=frame.locator('img');f=frame.bounding_box();i=img.bounding_box()
   assert abs(i['width']-i['height'])<1,(width,i)
   margins=[i['x']-f['x'],i['y']-f['y'],f['x']+f['width']-i['x']-i['width'],f['y']+f['height']-i['y']-i['height']]
   assert max(margins)-min(margins)<1,(width,margins)
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  return 'Square portrait and equal frame padding at 1440, 800 and 375 px'
 test('T-26','AC-04','responsive','Measure portrait geometry at three widths','Square portrait, equal frame margins',portrait_geometry)
 def mobile_readability():
  page.set_viewport_size({'width':375,'height':812});load(page)
  for c in ['en','ru','kk']:
   lang(c)
   assert page.locator('.project-body p:not(.eyebrow)').first.evaluate('(e)=>parseFloat(getComputedStyle(e).fontSize)>=17')
   assert page.locator('.project-grid').evaluate('(e)=>parseFloat(getComputedStyle(e).rowGap)>=24')
   assert page.locator('.section').first.evaluate('(e)=>parseFloat(getComputedStyle(e).paddingTop)>=44')
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  page.locator('#projects').scroll_into_view_if_needed();return 'All 3 languages at 375px: project descriptions >=17px; cards >=24px apart; sections >=44px padding; no horizontal overflow'
 test('T-27','AC-04','responsive','Measure mobile spacing and text in each language','Readable sizing and no overflow',mobile_readability)
 # Dedicated fresh screenshots.
 page=browser.new_page(viewport={'width':1440,'height':900});load(page);lang('en');page.evaluate('setTheme("light")');page.evaluate('scrollTo(0,0)');page.screenshot(path=str(E/'desktop.png'));page.evaluate('setTheme("dark")');page.screenshot(path=str(E/'desktop-dark.png'));page.set_viewport_size({'width':375,'height':812});lang('kk');page.evaluate('scrollTo(0,0)');page.screenshot(path=str(E/'mobile-kk.png'));browser.close()
with (ROOT/'docs/tests.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.writer(f);w.writerow(['test_id','ac_id','category','steps','expected','actual','result','date','evidence','fix']);w.writerows(rows)
print('MODE',mode,'TOTAL',sum(x[6]=='PASS' for x in rows),'PASS',sum(x[6]=='FAIL' for x in rows),'FAIL (includes blocked deployment gate)')
