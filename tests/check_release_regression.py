from pathlib import Path
import csv, threading, http.server, functools, shutil, os, json, traceback
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]; E=ROOT/'docs/evidence'; rows=[]
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT/'src'))); threading.Thread(target=server.serve_forever,daemon=True).start(); url=f'http://127.0.0.1:{server.server_port}/'
def load(page,blocked=False):
 import re
 page.goto('about:blank')
 h=(ROOT/'src/index.html').read_text()
 h=re.sub(r'<link[^>]*href="style.css"[^>]*>',lambda m:'<style>'+ (ROOT/'src/style.css').read_text()+'</style>',h)
 h=re.sub(r'<script[^>]*src="(?:content|app).js"[^>]*></script>','',h)
 storage='Object.defineProperty(window,"localStorage",{get(){throw new Error("blocked")}});' if blocked else 'Object.defineProperty(window,"localStorage",{value:{getItem(k){return window.__prefs?.[k]??null},setItem(k,v){(window.__prefs??={})[k]=v}}});'
 h=h.replace('</body>','<script>'+storage+'</script><script>'+ (ROOT/'src/content.js').read_text()+'</script><script>'+ (ROOT/'src/app.js').read_text()+'</script></body>')
 page.set_content(h,wait_until='load')
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),headless=True,args=['--no-sandbox']); print('Chromium',browser.version)
 ctx=browser.new_context(viewport={'width':1440,'height':900},reduced_motion='reduce'); page=ctx.new_page(); page.set_default_timeout(3000); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 load(page)
 def test(n,ac,cat,steps,expected,fn):
  n=f'T-{int(n[2:])+70}'
  try: actual=fn(); result='PASS'
  except Exception as ex: actual=(str(ex)[:300] or type(ex).__name__);result='FAIL';traceback.print_exc();
  if page.locator('#quick-dialog').evaluate('(e)=>e.open'):page.locator('#quick-dialog').evaluate('(e)=>e.close()')
  name=f'mrg-{n.lower()}.png';page.screenshot(path=str(E/name),animations='disabled');rows.append([n,ac,cat,steps,expected,actual,result,'2026-12-06','docs/evidence/'+name,'']);print(n,result,actual,flush=True)
 def lang(c):
  page.get_by_test_id('lang-'+c).click();assert page.locator('html').get_attribute('lang')==c;assert page.evaluate('document.title===PORTFOLIO_CONTENT[document.documentElement.lang].title');assert page.evaluate('Array.from(document.querySelectorAll("[data-i18n]")).every(e=>e.textContent===PORTFOLIO_CONTENT[document.documentElement.lang][e.dataset.i18n])');return c+' — all visible translation keys and title match'
 def nav():
  assert set(page.locator('[data-section]').evaluate_all('(es)=>es.map(e=>e.dataset.section)'))=={'intro','education','subjects','activities','projects','plans','contact','privacy'};assert page.locator('a[href^="#"]').evaluate_all('(es)=>es.every(a=>document.getElementById(a.hash.slice(1)))');return 'Eight required sections; every anchor resolves'
 def responsive(c):
  page.set_viewport_size({'width':375,'height':812});lang(c);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');return c+' — 375 px, no overflow'
 def api(method,endpoint,status):
  page.select_option('#api-method',method);page.select_option('#api-endpoint',endpoint);page.locator('#api-send').click();assert json.loads(page.locator('#api-output').inner_text())['status']==status;return f'{method} {endpoint} -> {status}'
 def room(time,dur,key):
  page.fill('#room-start',time);page.fill('#room-duration',str(dur));page.locator('#room-check').click();assert page.locator('#room-output').inner_text()==page.evaluate(f'translations()["{key}"]');return f'{time}, {dur} minutes -> {key}'
 for i,c in enumerate(['en','ru','kk'],32):test(f'T-{i}','AC-01','language',f'Select {c}','All translation keys match',lambda c=c:lang(c))
 test('T-35','AC-02','navigation','Inspect required anchors','Eight sections and valid links',nav)
 for i,c in enumerate(['en','ru','kk'],36):test(f'T-{i}','AC-04','responsive',f'375px {c}','No horizontal overflow',lambda c=c:responsive(c))
 page.set_viewport_size({'width':1440,'height':900});lang('en');page.evaluate('scrollTo(0,0)');page.screenshot(path=str(E/'release-regression-desktop.png'),animations='disabled')
 def theme():
  page.evaluate('savePreference("portfolio-theme","light")');lang('ru');assert page.evaluate('readPreference("portfolio-language")')=='ru';assert page.locator('html').get_attribute('data-theme')=='dark';assert page.locator('#theme-toggle').count()==0;assert page.evaluate('getComputedStyle(document.documentElement).colorScheme')=='dark';lang('en');return 'Dark-only; old light preference cannot switch theme; language adapter works'
 test('T-39','AC-09','appearance','Inspect dark-only state and language storage','Dark-only, language stored',theme)
 for i,(m,e,status) in enumerate([('GET','/api/profile',200),('POST','/api/profile',405),('GET','/api/unknown',404),('GET','/api/projects',200),('GET','/api/skills',200)],40):test(f'T-{i}','AC-12','api',m+' '+e,str(status),lambda m=m,e=e,status=status:api(m,e,status))
 for i,(t,d,k) in enumerate([('11:00',60,'free'),('10:30',60,'busy'),('09:00',60,'free'),('17:30',60,'invalid'),('11:00',0,'invalid'),('11:00',121,'invalid'),('13:00',30,'busy'),('11:00',1.5,'invalid')],45):test(f'T-{i}','AC-13','booking',f'{t}, {d} minutes',k,lambda t=t,d=d,k=k:room(t,d,k))
 def skill():
  page.locator('[data-skill=pythonInfo]').click();assert 'FastAPI' in page.locator('#skill-output').inner_text();lang('kk');assert page.locator('#skill-output').inner_text()==page.evaluate('translations().pythonInfo');return 'Skill context and localized selection persist'
 test('T-53','AC-14','skills','Select Python then KK','Localized detail',skill)
 def terminal():
  page.locator('[data-command=projects]').click();assert 'Smart Campus' in page.locator('#terminal-output').inner_text();page.locator('[data-command=contact]').click();assert page.locator('#terminal-output').inner_text()=='https://github.com/mrglnnn';return 'Allowlisted command outputs only'
 test('T-54','AC-15','terminal','Select projects and contact','Expected static output',terminal)
 def quick():
  lang('en');page.locator('#quick-open').click();assert page.locator('#quick-dialog').evaluate('(e)=>e.open');page.fill('#quick-search','backend lab');assert page.locator('#quick-results a:visible').count()==1
  page.keyboard.press('Escape');page.wait_for_function('!document.getElementById("quick-dialog").open');page.wait_for_function('document.activeElement.id==="quick-open"');page.keyboard.press('Control+k');page.wait_for_function('document.getElementById("quick-dialog").open');page.locator('#quick-results a[href="#lab"]').click();page.wait_for_function('!document.getElementById("quick-dialog").open');assert page.evaluate('location.hash')=='#lab';return 'Search, Escape, focus restoration, shortcut and anchor all work' 
 test('T-55','AC-16','navigation','Search palette, Escape, Ctrl+K, select lab','Search and navigation work',quick)
 def motion():
  assert page.locator('.page-ribbon').first.evaluate('(e)=>getComputedStyle(e).animationName')=='none';assert page.locator('.orbit').first.evaluate('(e)=>getComputedStyle(e).animationName')=='none';page.emulate_media(reduced_motion='no-preference');page.locator('#motion-toggle').click();assert page.locator('.orbit').first.evaluate('(e)=>getComputedStyle(e).animationPlayState')=='paused';page.locator('#motion-toggle').click();assert page.locator('.orbit').first.evaluate('(e)=>getComputedStyle(e).animationPlayState')=='running';assert page.locator('.page-ribbon').first.evaluate('(e)=>getComputedStyle(e).animationPlayState')=='running';page.emulate_media(reduced_motion='reduce');return 'Reduced motion and manual pause/resume verified'
 test('T-56','AC-17','accessibility','Reduced motion and pause toggle','Animation respects controls',motion)
 def privacy():
  assert page.locator('img').count()==0;assert '24B030980' not in page.locator('body').inner_text();assert page.evaluate('Array.from(document.querySelectorAll("a[href]")).every(a=>a.getAttribute("href").startsWith("#")||a.href.startsWith("https://"))');assert not errors,errors;return 'No images, ID or insecure external links; no page errors'
 test('T-57','AC-06','privacy','Inspect current source and runtime','Photo removed and safe links',privacy)
 def filters():
  page.locator('[data-filter=backend]').click();assert page.locator('#projects article:visible').count()==1;page.locator('#projects article:visible summary').click();assert page.locator('#projects article:visible details').get_attribute('open') is not None;page.locator('[data-filter=all]').click();assert page.locator('#projects article:visible').count()==4;return 'Project filters and details work'
 test('T-58','AC-10','projects','Filter, open detail, reset','Correct cards and details',filters)
 def fallback():
  c=browser.new_context(java_script_enabled=False);q=c.new_page();load(q);assert q.locator('noscript').is_visible();assert q.locator('#api-send').is_disabled();assert q.locator('#contact a').is_visible();c.close();return 'English fallback; inactive interactive buttons; contact remains'
 test('T-59','AC-07','fallback','Disable JavaScript','Readable fallback',fallback)
 def security():
  assert page.evaluate('setLanguage("__proto__")===false && setFilter("x")===false');assert page.evaluate('apiResult("GET","__proto__").status===404 && roomResult("99:99",60)==="invalid" && roomResult("11:00",[60])==="invalid"');return 'Invalid language/filter keys, types and time rejected'
 test('T-60','','security','Invalid language/filter, API path and room types','Reject invalid inputs',security)
 def keyboard():
  page.evaluate('scrollTo(0,0)');page.keyboard.press('Tab');page.locator('[data-testid=lang-en]').focus();page.keyboard.press('Enter');assert page.locator('html').get_attribute('lang')=='en';assert page.locator('[data-testid=lang-en]').evaluate('(e)=>getComputedStyle(e).outlineStyle!=="none"');return 'Visible focus and keyboard activation'
 test('T-61','AC-05','keyboard','Focus language control and press Enter','Keyboard language works',keyboard)
 def blocked_storage():
  c=browser.new_context();q=c.new_page();load(q,blocked=True);q.get_by_test_id('lang-ru').click();q.locator('#motion-toggle').click();assert q.locator('html').get_attribute('lang')=='ru';c.close();return 'Inline harness with storage access denied; controls work'
 test('T-62','AC-11','fallback','Deny storage access','Controls remain operational',blocked_storage)
 def content():
  assert page.locator('#projects article').count()==4 and '119' in page.locator('#education').inner_text();assert page.locator('#subjects article').count()==4;return 'Four projects, four learning groups, education and skill map'
 test('T-63','AC-03','content','Inspect learning and projects','Personal content remains',content)
 def ribbons():
  page.emulate_media(reduced_motion='no-preference');page.evaluate('scrollTo(0,0)');r=page.locator('.page-ribbon').first;a=r.evaluate('(e)=>getComputedStyle(e).transform');page.wait_for_timeout(900);b=r.evaluate('(e)=>getComputedStyle(e).transform');assert a!=b,(a,b);assert page.locator('.page-atmosphere').evaluate('(e)=>getComputedStyle(e).position')=='fixed';assert page.locator('.page-atmosphere').evaluate('(e)=>getComputedStyle(e).pointerEvents')=='none';page.locator('#motion-toggle').click();assert r.evaluate('(e)=>getComputedStyle(e).animationPlayState')=='paused';a=r.evaluate('(e)=>getComputedStyle(e).transform');page.wait_for_timeout(350);assert a==r.evaluate('(e)=>getComputedStyle(e).transform');page.locator('#motion-toggle').click();page.emulate_media(reduced_motion='reduce');return 'Viewport ribbon transform changes over time; fixed layer; pause stops movement'
 test('T-64','AC-17','motion','Measure ribbon transform before/after; pause','Motion changes; pause freezes',ribbons)
 page.set_viewport_size({'width':375,'height':812});lang('kk');page.evaluate('scrollTo(0,0)');page.screenshot(path=str(E/'release-regression-mobile.png'),animations='disabled');page.set_viewport_size({'width':1440,'height':900});lang('en');page.locator('#api-send').scroll_into_view_if_needed();page.screenshot(path=str(E/'release-regression-lab.png'),animations='disabled');browser.close()
server.shutdown()
with (E/'release-regression-test-results.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['test_id','ac_id','category','steps','expected','actual','result','date','evidence','fix']);w.writerows(rows)
print('TOTAL',len(rows),'PASS',sum(x[6]=='PASS' for x in rows),'FAIL',sum(x[6]=='FAIL' for x in rows))
