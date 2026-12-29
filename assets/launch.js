'use strict';
const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
const tabs=$$('[role=tab]'), slides=$$('.slide');
let n=0;
function translate(l){
  document.documentElement.lang=l;
  $$('[data-en]').forEach(e=>e.textContent=e.dataset[l]);
  $$('[data-language]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.language===l));
  document.title=l==='es'?'Axel Gaitan — Desarrollo web y automatización':'Axel Gaitan — Web development & automation';
}
$$('[data-language]').forEach(b=>b.onclick=()=>{
  translate(b.dataset.language);
  try{localStorage.setItem('portfolio-lang',b.dataset.language)}catch{}
});
try{translate(localStorage.getItem('portfolio-lang')==='es'?'es':'en')}catch{}
$('.print').onclick=()=>window.print();
function show(i,share=true){
  n=(i+slides.length)%slides.length;
  if(share && /^https?:$/.test(location.protocol))history.replaceState(null,'','#'+slides[n].id);
  slides.forEach((s,k)=>s.hidden=k!==n);
  tabs.forEach((x,k)=>{x.setAttribute('aria-selected',k===n);x.tabIndex=k===n?0:-1});
  const bar=$('.tabs'),tab=tabs[n];
  bar.scrollLeft+=tab.getBoundingClientRect().left-bar.getBoundingClientRect().left-(bar.clientWidth-tab.offsetWidth)/2;
  $('#position').textContent=String(n+1).padStart(2,'0')+' / 06   ·   '+tab.textContent;
}
tabs.forEach((x,k)=>x.onclick=()=>show(k));
show(0,false);
$('#prev').onclick=()=>show(n-1);
$('#next').onclick=()=>show(n+1);
$('.tabs').onkeydown=e=>{
  const target={ArrowRight:n+1,ArrowLeft:n-1,Home:0,End:slides.length-1}[e.key];
  if(target!==undefined){show(target);tabs[n].focus();e.preventDefault()}
};
slides.forEach(s=>{
  const cap=globalThis.AG_PREVIEWS?.[s.id],figure=s.querySelector('figure');
  if(cap){
    const img=new Image();
    img.alt=cap.alt;
    img.onload=()=>figure.replaceChildren(img);
    img.src=cap.src;
  }
  let start;
  figure.ontouchstart=e=>start=e.touches[0];
  figure.ontouchend=e=>{
    if(!start)return;
    const dx=e.changedTouches[0].clientX-start.clientX,dy=e.changedTouches[0].clientY-start.clientY;
    if(Math.abs(dx)>50&&Math.abs(dx)>Math.abs(dy))show(n+(dx<0?1:-1));
    start=null;
  };
  const button=s.querySelector('.more'),panel=button.nextElementSibling;
  panel.id=s.id+'-checks';
  button.setAttribute('aria-controls',panel.id);
  button.onclick=()=>{
    const open=button.getAttribute('aria-expanded')!=='true';
    button.setAttribute('aria-expanded',open);panel.inert=!open;
  };
});
for(const a of $$('.case-link')){
  a.addEventListener('click',()=>{if(location.hash===a.hash)hash()});
}
const options=$$('.row,.neither');
options.forEach(b=>b.onclick=()=>{
  options.forEach(r=>r.setAttribute('aria-pressed',r===b));
  $('#answer').hidden=false;
});
function hash(){
  const i=slides.findIndex(s=>'#'+s.id===location.hash);
  if(i>=0){show(i,false);$('#work').scrollIntoView()}
}
addEventListener('hashchange',hash);hash();
if('IntersectionObserver' in window){
  document.documentElement.classList.add('js');
  const o=new IntersectionObserver(es=>es.forEach(e=>{
    if(e.isIntersecting){e.target.classList.add('seen');o.unobserve(e.target)}
  }),{threshold:.04});
  $$('.reveal').forEach(e=>o.observe(e));
}
