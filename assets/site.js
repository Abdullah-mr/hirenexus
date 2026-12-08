{
const BRAND = "Aussie Worldwide Recruitment"; /* change the name here and it updates on every page */
document.querySelectorAll('[data-brand]').forEach(e => e.textContent = BRAND);
const nav = document.getElementById('nav');
const mb = nav && nav.querySelector('.menu-btn');
if (mb) mb.addEventListener('click', () => { const o = nav.classList.toggle('open'); mb.setAttribute('aria-expanded', o); });
nav && nav.querySelectorAll('.links>a').forEach(a => a.addEventListener('click', () => nav.classList.remove('open')));
document.querySelectorAll('.dd').forEach(dd => { const b = dd.querySelector('button');
  b.addEventListener('click', () => { document.querySelectorAll('.dd').forEach(x => { if (x !== dd) x.classList.remove('open'); }); const o = dd.classList.toggle('open'); b.setAttribute('aria-expanded', o); });
  document.addEventListener('click', e => { if (!dd.contains(e.target)) dd.classList.remove('open'); }); });
document.querySelectorAll('.filters button').forEach(b => b.addEventListener('click', () => {
  document.querySelectorAll('.filters button').forEach(x => x.classList.toggle('on', x === b));
  document.querySelectorAll('.rv').forEach(r => r.hidden = b.dataset.f != 'all' && r.dataset.t != b.dataset.f);
}));
}
