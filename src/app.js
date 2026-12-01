'use strict';
const languageButtons=[...document.querySelectorAll('[data-testid^="lang-"]')];
const filterButtons=[...document.querySelectorAll('[data-filter]')];
const themeButton=document.querySelector('#theme-toggle');
const cards=[...document.querySelectorAll('#projects article')];
let currentFilter='all';
function readPreference(key){try{return localStorage.getItem(key)}catch{return null}}
function savePreference(key,value){try{localStorage.setItem(key,value)}catch{/* preferences are optional */}}
function updateLabels(){const content=PORTFOLIO_CONTENT[document.documentElement.lang];const dark=document.documentElement.dataset.theme==='dark';document.querySelector('#theme-label').textContent=content[dark?'light':'dark'];themeButton.setAttribute('aria-pressed',String(dark));document.querySelector('#project-count').textContent=content.count+': '+cards.filter(c=>!c.hidden).length+' / '+cards.length}
function setLanguage(code){if(!Object.hasOwn(PORTFOLIO_CONTENT,code))return false;const content=PORTFOLIO_CONTENT[code];document.querySelectorAll('[data-i18n]').forEach(el=>{el.textContent=content[el.dataset.i18n]});document.querySelectorAll('[data-i18n-aria]').forEach(el=>el.setAttribute('aria-label',content[el.dataset.i18nAria]));document.querySelectorAll('[data-i18n-alt]').forEach(el=>el.setAttribute('alt',content[el.dataset.i18nAlt]));document.documentElement.lang=code;document.title=content.title;document.querySelector('meta[name="description"]').content=content.description;languageButtons.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.testid==='lang-'+code)));savePreference('portfolio-language',code);updateLabels();return true}
function setTheme(theme){if(!['light','dark'].includes(theme))return false;document.documentElement.dataset.theme=theme;savePreference('portfolio-theme',theme);updateLabels();return true}
function setFilter(value){if(!['all','backend','engineering','web'].includes(value))return false;currentFilter=value;cards.forEach(c=>c.hidden=value!=='all'&&c.dataset.category!==value);filterButtons.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.filter===value)));updateLabels();return true}
languageButtons.forEach(b=>{b.disabled=false;b.addEventListener('click',()=>setLanguage(b.dataset.testid.slice(5)))});filterButtons.forEach(b=>{b.disabled=false;b.addEventListener('click',()=>setFilter(b.dataset.filter))});themeButton.disabled=false;themeButton.addEventListener('click',()=>setTheme(document.documentElement.dataset.theme==='dark'?'light':'dark'));
setLanguage(readPreference('portfolio-language')||'en')||setLanguage('en');setTheme(readPreference('portfolio-theme')||'light')||setTheme('light');setFilter('all');
