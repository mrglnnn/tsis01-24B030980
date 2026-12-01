'use strict';
const languageButtons = [...document.querySelectorAll('[data-testid^="lang-"]')];
function setLanguage(code) {
  if (!Object.hasOwn(PORTFOLIO_CONTENT, code)) return false;
  const content = PORTFOLIO_CONTENT[code];
  document.querySelectorAll('[data-i18n]').forEach(el => {
    const key = el.dataset.i18n;
    if (Object.hasOwn(content, key)) el.textContent = content[key];
  });
  document.querySelectorAll('[data-i18n-aria]').forEach(el => {
    el.setAttribute('aria-label', content[el.dataset.i18nAria]);
  });
  document.documentElement.lang = code;
  document.title = content.title;
  document.querySelector('meta[name="description"]').content = content.description;
  languageButtons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.testid === `lang-${code}`)));
  return true;
}
languageButtons.forEach(button => {
  button.disabled = false;
  button.addEventListener('click', () => setLanguage(button.dataset.testid.slice(5)));
});
setLanguage('en');
