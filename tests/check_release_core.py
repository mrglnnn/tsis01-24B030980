from pathlib import Path
import csv,re,shutil,os
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]; E=R/'docs/evidence'; rows=[]
h=(R/'src/index.html').read_text();h=re.sub(r'<link[^>]*href="style.css"[^>]*>',lambda _: '<style>'+(R/'src/style.css').read_text()+'</style>',h);h=re.sub(r'<script[^>]*src="(?:content|app).js"[^>]*></script>','',h);h=h.replace('</body>','<script>'+(R/'src/content.js').read_text()+'</script><script>'+(R/'src/app.js').read_text()+'</script></body>')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':900});page.set_content(h);page.set_default_timeout(3000);core=page.locator('.orbital');panel=page.locator('.core-visual')
 def test(n,ac,category,steps,expected,fn):
  try: actual=fn();result='PASS'
  except Exception as ex: actual=str(ex) or type(ex).__name__;result='FAIL'
  evidence=f'mrg-t-{n}.png';page.screenshot(path=str(E/evidence));rows.append([f'T-{n}',ac,category,steps,expected,actual,result,'2026-12-06','docs/evidence/'+evidence,'']);print(n,result,actual,flush=True)
 def transform():return core.evaluate('(e)=>getComputedStyle(e).transform')
 def drift():
  a=transform();page.wait_for_timeout(900);assert a!=transform();return 'Core moves without pointer input'
 def pointer():
  r=panel.bounding_box();page.mouse.move(r['x']+r['width']*.12,r['y']+r['height']*.45);page.wait_for_timeout(650);a=core.evaluate('(e)=>parseFloat(e.style.getPropertyValue("--core-ry"))');page.mouse.move(r['x']+r['width']*.88,r['y']+r['height']*.45);page.wait_for_timeout(650);z=core.evaluate('(e)=>parseFloat(e.style.getPropertyValue("--core-ry"))');assert a<-8 and z>8,(a,z);return f'Left/right pointer tilt {a:.1f}/{z:.1f} degrees'
 def pause():
  page.locator('#motion-toggle').click();a=transform();page.wait_for_timeout(500);assert a==transform();page.locator('#motion-toggle').click();page.wait_for_timeout(600);assert a!=transform();return 'Freeze and resume verified'
 def reduced():
  page.emulate_media(reduced_motion='reduce');page.wait_for_timeout(150);a=transform();page.wait_for_timeout(450);assert a==transform();assert core.evaluate('(e)=>parseFloat(e.style.getPropertyValue("--core-x"))')==0;return 'Reduced motion centers core and stops drift'
 def mobile():
  page.set_viewport_size({'width':375,'height':812});page.emulate_media(reduced_motion='no-preference');panel.scroll_into_view_if_needed();page.wait_for_timeout(800);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');assert page.evaluate('(()=>{const p=document.querySelector(".core-visual"),c=document.querySelector(".orbital");return Math.abs(parseFloat(c.style.getPropertyValue("--core-x")))<=p.clientWidth*.15+.1 && Math.abs(parseFloat(c.style.getPropertyValue("--core-y")))<=p.clientHeight*.12+.1})()');return '375 px: drift bounded and no horizontal overflow'
 test(135,'AC-18','motion','Sample core transform 900 ms apart','Autonomous drift',drift)
 test(136,'AC-18','motion','Move pointer to left and right of core','Opposite tilt',pointer)
 test(137,'AC-17','accessibility','Pause and resume','Freeze and restart',pause)
 test(138,'AC-17','accessibility','Enable reduced motion','Centered, static core',reduced)
 test(139,'AC-18','responsive','Animate at 375 px','Bounded motion and no overflow',mobile)
 page.set_viewport_size({'width':1440,'height':900});page.evaluate('scrollTo(0,0)');page.wait_for_timeout(400);page.screenshot(path=str(E/'release-core-desktop.png'));b.close()
with (E/'release-core-test-results.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['test_id','ac_id','category','steps','expected','actual','result','date','evidence','fix']);w.writerows(rows)
print('TOTAL',len(rows),'PASS',sum(r[6]=='PASS' for r in rows))
