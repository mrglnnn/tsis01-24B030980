'use strict';
const languageButtons=[...document.querySelectorAll('[data-testid^="lang-"]')];
const filterButtons=[...document.querySelectorAll('[data-filter]')];
const cards=[...document.querySelectorAll('#projects article')];
let currentFilter='all';
function readPreference(key){try{return localStorage.getItem(key)}catch{return null}}
function savePreference(key,value){try{localStorage.setItem(key,value)}catch{/* preferences are optional */}}
function updateLabels(){const content=PORTFOLIO_CONTENT[document.documentElement.lang];document.querySelector('#project-count').textContent=content.count+': '+cards.filter(c=>!c.hidden).length+' / '+cards.length}
function setLanguage(code){if(!Object.hasOwn(PORTFOLIO_CONTENT,code))return false;const content=PORTFOLIO_CONTENT[code];document.querySelectorAll('[data-i18n]').forEach(el=>{el.textContent=content[el.dataset.i18n]});document.querySelectorAll('[data-i18n-aria]').forEach(el=>el.setAttribute('aria-label',content[el.dataset.i18nAria]));document.querySelectorAll('[data-i18n-alt]').forEach(el=>el.setAttribute('alt',content[el.dataset.i18nAlt]));document.documentElement.lang=code;document.title=content.title;document.querySelector('meta[name="description"]').content=content.description;languageButtons.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.testid==='lang-'+code)));savePreference('portfolio-language',code);updateLabels();return true}
function setFilter(value){if(!['all','backend','engineering','web'].includes(value))return false;currentFilter=value;cards.forEach(c=>c.hidden=value!=='all'&&c.dataset.category!==value);filterButtons.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.filter===value)));updateLabels();return true}
languageButtons.forEach(b=>{b.disabled=false;b.addEventListener('click',()=>setLanguage(b.dataset.testid.slice(5)))});filterButtons.forEach(b=>{b.disabled=false;b.addEventListener('click',()=>setFilter(b.dataset.filter))});
setLanguage(readPreference('portfolio-language')||'en')||setLanguage('en');document.documentElement.dataset.theme='dark';setFilter('all');
// MRG interactive lab. Pure browser simulations; no arbitrary command execution.
const byId=id=>document.getElementById(id);
let apiState=null,roomState='roomReady',skillState='skillHint',commandState='whoami',paused=false;
const translations=()=>PORTFOLIO_CONTENT[document.documentElement.lang];
function apiResult(method,endpoint){
 const routes={'/api/profile':{name:'Aman Margulan',university:'KBTU',year:3,focus:'Backend Development'},'/api/projects':['Smart Campus','Iris ML API','Appsmith','MRG Portfolio'],'/api/skills':['Python','Java','SQL','Git','REST','Testing']};
 if(!Object.hasOwn(routes,endpoint))return {status:404,error:'Not Found'};
 if(method!=='GET')return {status:405,error:'Method Not Allowed'};
 return {status:200,data:routes[endpoint]};
}
function roomResult(time,duration){if(typeof time!=='string'||!/^\d{2}:\d{2}$/.test(time)||typeof duration!=='number'||!Number.isInteger(duration)||duration<1||duration>120)return 'invalid';const [h,m]=time.split(':').map(Number);if(h>23||m>59)return 'invalid';const start=h*60+m,end=start+duration;if(start<480||end>1080)return 'invalid';return [[600,660],[780,870]].some(([a,b])=>start<b&&end>a)?'busy':'free'}
const commandKeys={whoami:'termWho',skills:'termSkills',projects:'termProjects',help:'termHelp'};
function renderInteractive(){const t=translations();byId('api-status').textContent=t[apiState?apiState.status===200?'ok':apiState.status===404?'notFound':'badMethod':'await'];byId('room-output').textContent=t[roomState];byId('skill-output').textContent=t[skillState];byId('command-name').textContent=commandState;byId('terminal-output').textContent=commandState==='contact'?'https://github.com/mrglnnn':t[commandKeys[commandState]];byId('motion-toggle').textContent=t[paused?'resume':'motion'];byId('motion-toggle').setAttribute('aria-pressed',String(paused));}
const oldLanguage=setLanguage;setLanguage=function(code){const result=oldLanguage(code);if(result){renderInteractive();filterQuick()}return result};
byId('api-send').addEventListener('click',()=>{apiState=apiResult(byId('api-method').value,byId('api-endpoint').value);byId('api-output').textContent=JSON.stringify(apiState,null,2);const p=byId('pipeline');p.classList.remove('active','error');void p.offsetWidth;p.classList.add('active');p.classList.toggle('error',apiState.status!==200);renderInteractive()});
for(const id of ['api-method','api-endpoint'])byId(id).addEventListener('change',()=>{apiState=null;byId('api-output').textContent='{ }';byId('pipeline').classList.remove('active','error');renderInteractive()});
byId('room-check').addEventListener('click',()=>{roomState=roomResult(byId('room-start').value,byId('room-duration').valueAsNumber);renderInteractive()});
for(const id of ['room-start','room-duration'])byId(id).addEventListener('input',()=>{roomState='roomReady';renderInteractive()});
for(const b of document.querySelectorAll('[data-skill]')){b.disabled=false;b.addEventListener('click',()=>{skillState=b.dataset.skill;document.querySelectorAll('[data-skill]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));renderInteractive()})}
for(const b of document.querySelectorAll('[data-command]')){b.disabled=false;b.addEventListener('click',()=>{commandState=b.dataset.command;document.querySelectorAll('[data-command]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));renderInteractive()})}
const dialog=byId('quick-dialog');let opener=null, navigating=false;
function filterQuick(){const q=byId('quick-search').value.trim().toLocaleLowerCase();let count=0;for(const a of byId('quick-results').querySelectorAll('a')){a.hidden=!a.textContent.toLocaleLowerCase().includes(q);if(!a.hidden)count++}byId('quick-empty').hidden=count>0}
function openQuick(){if(dialog.open)return;navigating=false;opener=document.activeElement;byId('quick-search').value='';filterQuick();dialog.showModal();byId('quick-search').focus()}
byId('quick-open').addEventListener('click',openQuick);byId('quick-close').addEventListener('click',closeQuick);byId('quick-search').addEventListener('input',filterQuick);function closeQuick(){dialog.close();if(!navigating&&opener&&opener.isConnected)opener.focus({preventScroll:true})}dialog.addEventListener('close',()=>{if(!navigating&&opener&&opener.isConnected)opener.focus({preventScroll:true})});dialog.addEventListener('keydown',e=>{if(e.key==='Escape'){e.preventDefault();closeQuick()}});byId('quick-results').addEventListener('click',e=>{const a=e.target.closest('a');if(a){e.preventDefault();navigating=true;const target=document.getElementById(a.hash.slice(1));closeQuick();if(target){target.tabIndex=-1;target.focus({preventScroll:true});location.hash=a.hash;target.scrollIntoView()}}});document.addEventListener('keydown',e=>{if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'){e.preventDefault();openQuick()}});
byId('motion-toggle').addEventListener('click',()=>{paused=!paused;document.documentElement.classList.toggle('motion-paused',paused);renderInteractive()});
for(const id of ['api-send','room-check','quick-open','motion-toggle'])byId(id).disabled=false;
const sections=[...document.querySelectorAll('main>section')];function onScroll(){const max=document.documentElement.scrollHeight-innerHeight;document.querySelector('.scroll-progress').style.width=(max>0?Math.min(100,100*scrollY/max):0)+'%';let active=sections[0];for(const sec of sections){if(sec.getBoundingClientRect().top<=innerHeight*.35)active=sec}document.querySelectorAll('nav a').forEach(a=>{if(a.hash==='#'+active.id)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current')})}window.addEventListener('scroll',onScroll,{passive:true});onScroll();
if('IntersectionObserver'in window){const io=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('reveal');io.unobserve(e.target)}}),{threshold:.08});sections.forEach(s=>io.observe(s))}renderInteractive();filterQuick();

if(matchMedia("(pointer:fine)").matches){document.querySelectorAll(".project,.tile").forEach(card=>card.addEventListener("pointermove",e=>{const r=card.getBoundingClientRect();card.style.setProperty("--spot-x",`${e.clientX-r.left}px`);card.style.setProperty("--spot-y",`${e.clientY-r.top}px`)}))}

// Organic drift: independent random targets, damped interpolation and bounded pointer attraction.
// Only the decorative transform is updated. Pointer coordinates are never retained or transmitted.
(()=>{
 const panel=document.querySelector('.core-visual'), core=panel.querySelector('.orbital');
 const reduce=matchMedia('(prefers-reduced-motion: reduce)');
 let x=0,y=0,rx=0,ry=0,rz=0,g=0,tx=0,ty=0,tr=0,next=0,last=0,frame=0,visible=true,pointer=null;
 const clamp=(v,lo,hi)=>Math.min(hi,Math.max(lo,v));
 function stop(){if(frame)cancelAnimationFrame(frame);frame=0;last=0;}
 function paint(){core.style.setProperty('--core-x',`${x.toFixed(2)}px`);core.style.setProperty('--core-y',`${y.toFixed(2)}px`);core.style.setProperty('--core-rx',`${rx.toFixed(2)}deg`);core.style.setProperty('--core-ry',`${ry.toFixed(2)}deg`);core.style.setProperty('--core-rz',`${rz.toFixed(2)}deg`);core.style.setProperty('--core-glow',`${g.toFixed(2)}px`);}
 function enabled(){return !paused&&!reduce.matches&&!document.hidden&&visible;}
 function tick(now){frame=0;if(!enabled()){last=0;return}const dt=last?Math.min(50,now-last):16;last=now;
  const w=panel.clientWidth,h=panel.clientHeight,limitX=Math.min(82,w*.15),limitY=Math.min(60,h*.12);
  if(now>=next){tx=(Math.random()*2-1)*limitX;ty=(Math.random()*2-1)*limitY;tr=(Math.random()*2-1)*16;next=now+650+Math.random()*1100;}
  const px=pointer?pointer.x:0,py=pointer?pointer.y:0;
  const aimX=clamp(tx*.75+px*limitX*.9,-limitX,limitX),aimY=clamp(ty*.75+py*limitY*.9,-limitY,limitY);
  const a=1-Math.exp(-dt/(pointer?145:410));x+=(aimX-x)*a;y+=(aimY-y)*a;rx+=((-py*17)-rx)*a;ry+=((px*20)-ry)*a;rz+=(tr-rz)*a;g+=((pointer?20:0)-g)*a;paint();frame=requestAnimationFrame(tick);
 }
 function sync(){if(!enabled()){stop();if(reduce.matches){x=y=rx=ry=rz=g=0;paint()}return}if(!frame)frame=requestAnimationFrame(tick);}
 panel.addEventListener('pointermove',e=>{if(e.pointerType==='touch'||!enabled())return;const r=panel.getBoundingClientRect();pointer={x:clamp((e.clientX-r.left)/r.width*2-1,-1,1),y:clamp((e.clientY-r.top)/r.height*2-1,-1,1)}},{passive:true});
 panel.addEventListener('pointerleave',()=>{pointer=null});panel.addEventListener('pointercancel',()=>{pointer=null});
 byId('motion-toggle').addEventListener('click',()=>{pointer=null;sync()});
 reduce.addEventListener('change',()=>{pointer=null;sync()});document.addEventListener('visibilitychange',()=>{pointer=null;sync()});
 if('IntersectionObserver' in window){new IntersectionObserver(([entry])=>{visible=entry.isIntersecting;if(!visible)pointer=null;sync()},{threshold:0}).observe(panel)}
 sync();
})();
