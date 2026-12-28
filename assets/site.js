'use strict';
// Keep shared portfolio links clean without changing section navigation.
if (/^https?:$/.test(location.protocol) && location.search) {
  const url = new URL(location.href);
  if (url.searchParams.has('utm_source')) {
    url.searchParams.delete('utm_source');
    history.replaceState(history.state, '', url.href);
  }
}
const translations=document.querySelectorAll('[data-en][data-es]');
function language(value){const lang=value==='es'?'es':'en';document.documentElement.lang=lang;for(const node of translations)node.textContent=node.dataset[lang];for(const button of document.querySelectorAll('[data-language]'))button.setAttribute('aria-pressed',String(button.dataset.language===lang));document.title=lang==='es'?'Axel Gaitan — Proyectos destacados':'Axel Gaitan — Selected Work';try{localStorage.setItem('ag-editorial-language',lang)}catch{}}
for(const button of document.querySelectorAll('[data-language]'))button.addEventListener('click',()=>language(button.dataset.language));
try{language(localStorage.getItem('ag-editorial-language')||'en')}catch{language('en')}
function openHash(){const id=location.hash.slice(1);const target=document.getElementById(id);const detail=target?.querySelector('details');if(detail)detail.open=true}
window.addEventListener('hashchange',openHash);openHash();
const progress=document.querySelector('.reading-progress');let scheduled=false;function update(){const max=document.documentElement.scrollHeight-innerHeight;progress.style.transform=`scaleX(${max>0?Math.max(0,Math.min(1,scrollY/max)):0})`;scheduled=false}function queue(){if(!scheduled){scheduled=true;requestAnimationFrame(update)}}window.addEventListener('scroll',queue,{passive:true});window.addEventListener('resize',queue);for(const detail of document.querySelectorAll('details'))detail.addEventListener('toggle',queue);queue();

// Editorial index: keyboard focus, pointer hover and touch disclosure select a case.
const previewImg=document.getElementById('preview-image');
const previewPlace=document.getElementById('preview-placeholder');
const previewCaption=document.getElementById('preview-caption').querySelector('[data-en]')||document.getElementById('preview-caption');
const previewLink=document.getElementById('preview-demo');
const previewMat=document.querySelector('.preview-mat');
const previewNote=document.getElementById('preview-note');
const previewRows=[...document.querySelectorAll('.index-entry')];
let activeCase='workbook';
const liveCaptures=globalThis.AG_PREVIEWS||{};
const embeddedWorkbook=previewImg.getAttribute('src');
const localProof={workbook:{src:embeddedWorkbook,en:'Original desktop prototype',es:'Prototipo original de escritorio',alt:'Workbook Studio original desktop prototype with synthetic data'}};
function previewSelect(id){
 const row=document.getElementById(id);if(!row||!previewRows.includes(row))return;
 activeCase=id;const name=row.querySelector('.entry-title strong').textContent;
 const folio=row.querySelector('.folio').textContent;
 const demo=row.querySelector('.demo-link');const proof=liveCaptures[id]||localProof[id];
 previewRows.forEach(r=>r.dataset.active=String(r===row));
 previewMat.dataset.project=id;
 document.getElementById('preview-name').textContent=name;document.getElementById('preview-number').textContent=folio;document.getElementById('preview-folio').textContent=folio;
 previewLink.hidden=!demo;if(demo)previewLink.href=demo.href;else previewLink.removeAttribute('href');
 const note=id==='aula-docente'?{en:'Private product · no public screenshot',es:'Producto privado · sin captura pública'}:{en:'Live screenshot pending · open the working demo',es:'Captura web pendiente · abrí la demo funcional'};
 const caption=proof?{en:proof.en,es:proof.es}:note;
 previewCaption.dataset.en=name+' / '+caption.en;previewCaption.dataset.es=name+' / '+caption.es;
 previewCaption.textContent=previewCaption.dataset[document.documentElement.lang];
 previewNote.textContent=note[document.documentElement.lang];
 previewImg.hidden=!proof;previewPlace.hidden=!!proof;
 if(proof){previewImg.src=proof.src;previewImg.alt=proof.alt||name;}
}
previewImg.addEventListener('error',()=>{previewImg.hidden=true;previewPlace.hidden=false;previewNote.textContent=document.documentElement.lang==='es'?'Captura no disponible':'Screenshot unavailable';previewCaption.textContent=document.getElementById('preview-name').textContent+' / '+previewNote.textContent;});
for(const row of previewRows){const summary=row.querySelector('summary');summary.addEventListener('pointerenter',()=>previewSelect(row.id));summary.addEventListener('focus',()=>previewSelect(row.id));row.querySelector('details').addEventListener('toggle',e=>{if(e.target.open)previewSelect(row.id)});}
for(const b of document.querySelectorAll('[data-language]'))b.addEventListener('click',()=>previewSelect(activeCase));
window.addEventListener('hashchange',()=>{if(previewRows.some(r=>r.id===location.hash.slice(1)))previewSelect(location.hash.slice(1))});
previewSelect(previewRows.some(r=>r.id===location.hash.slice(1))?location.hash.slice(1):'workbook');
