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
const progress=document.querySelector('.reading-progress');let scheduled=false;function update(){const max=document.documentElement.scrollHeight-innerHeight;progress.style.transform=`scaleX(${max>0?Math.max(0,Math.min(1,scrollY/max)):0})`;scheduled=false}function queue(){if(!scheduled){scheduled=true;requestAnimationFrame(update)}}window.addEventListener('scroll',queue,{passive:true});window.addEventListener('resize',queue);for(const detail of document.querySelectorAll('details'))detail.addEventListener('toggle',queue);queue();


const spread = document.querySelector('.work-spread');
const rows = [...spread.querySelectorAll('.index-entry')];
const archive = spread.querySelector('.archive');
const figure = spread.querySelector('.project-preview');
const mat = figure.querySelector('.preview-mat');
const img = document.getElementById('preview-image');
const placeholder = document.getElementById('preview-placeholder');
const demo = document.getElementById('preview-demo');
const caption = document.querySelector('#preview-caption [data-en]');
const note = document.getElementById('preview-note');
const shots = {...globalThis.AG_PREVIEWS};
shots.workbook ??= {src:img.getAttribute('src'),alt:img.alt,en:'Desktop prototype',es:'Prototipo de escritorio'};
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const es = () => document.documentElement.lang === 'es';
const title = row => row.querySelector('.entry-title strong').textContent;
const wrap = n => (n + rows.length) % rows.length;
const byHash = () => rows.findIndex(r => r.id === location.hash.slice(1));
let current = -1;
let motion;
spread.classList.add('carousel');
spread.setAttribute('role','region');
spread.prepend(figure.parentElement);
const stage = document.createElement('div');
stage.className = 'slides';
figure.prepend(stage);
stage.append(mat);
const nav = document.createElement('div');
nav.className = 'slide-nav';
figure.append(nav);
const live = document.createElement('span');
live.setAttribute('role','status');
live.className = 'slide-status';
nav.append(live);
const markers = rows.map((row,i) => {
  const button = document.createElement('button');
  button.type = 'button';
  button.title = title(row);
  button.setAttribute('aria-label', title(row));
  button.addEventListener('click', () => select(i,i-current));
  nav.append(button);
  return button;
});
const sides = [-1,1].map(step => {
  const button = document.createElement('button');
  button.type = 'button';
  button.className = step < 0 ? 'side prev' : 'side next';
  button.innerHTML = '<span class="side-shot" aria-hidden="true"></span><span class="side-arrow" aria-hidden="true">'+(step<0?'←':'→')+'</span>';
  button.onclick = () => select(wrap(current+step),step);
  stage.append(button);
  return button;
});
function labels(){
  const row = rows[current];
  const proof = shots[row.id];
  const fallback = row.id === 'aula-docente'
    ? (es()?'Producto privado · acceso restringido':'Private product · restricted access')
    : (es()?'Vista previa no disponible':'Preview unavailable');
  note.textContent = fallback;
  caption.textContent = proof ? proof[es()?'es':'en'] : fallback;
  spread.setAttribute('aria-label', es()?'Proyectos destacados':'Selected work');
  spread.setAttribute('aria-roledescription', es()?'carrusel':'carousel');
  sides.forEach((button,i) => {
    const neighbor = rows[wrap(current+(i?1:-1))];
    button.setAttribute('aria-label',(es()?(i?'Siguiente':'Anterior'):(i?'Next':'Previous'))+' · '+title(neighbor));
  });
  live.textContent = title(row)+' · '+(current+1)+' / '+rows.length;
}
function select(index,dir,expand=false){
  if(index===current){
    if(expand) rows[index].querySelector('details').open=true;
    return;
  }
  const row = rows[index];
  const wasOpen = current>=0 && rows[current].querySelector('details').open;
  const hadFocus = archive.contains(document.activeElement);
  motion?.cancel();
  current=index;
  rows.forEach((item,i)=>{
    item.hidden = i!==index;
    item.dataset.active = String(i===index);
    item.querySelector('details').open = i===index && (expand||wasOpen);
    markers[i].setAttribute('aria-current',String(i===index));
  });
  const source = row.querySelector('.demo-link');
  demo.hidden = !source;
  if(source) demo.href=source.href;
  else demo.removeAttribute('href');
  const number = row.querySelector('.folio').textContent;
  document.getElementById('preview-folio').textContent=number;
  document.getElementById('preview-number').textContent=number;
  document.getElementById('preview-name').textContent=title(row);
  const proof=shots[row.id];
  mat.dataset.project=row.id;
  placeholder.hidden=!!proof;
  img.hidden=!proof;
  if(proof){ img.alt=proof.alt||title(row); img.src=proof.src; }
  sides.forEach((button,i)=>{
    const next=rows[wrap(index+(i?1:-1))];
    const thumb=button.firstElementChild;
    thumb.dataset.project=next.id;
    thumb.replaceChildren();
    if(shots[next.id]){
      const photo=new Image();
      photo.alt=''; photo.src=shots[next.id].src;
      thumb.append(photo);
    }else thumb.textContent=title(next);
  });
  labels();
  if(hadFocus) row.querySelector('summary').focus({preventScroll:true});
  if(dir && byHash()>=0) history.replaceState(history.state,'','#'+row.id);
  if(dir && !reduced.matches){
    const ease={duration:420,easing:'cubic-bezier(.2,.75,.22,1)'};
    for(const el of [mat,row]){
      el.getAnimations().forEach(a=>a.cancel());
      el.animate([{opacity:.3,transform:'translateX('+Math.sign(dir)*(el===mat?12:4)+'%)'},{opacity:1,transform:'none'}],ease);
    }
  }
  queue();
}
img.addEventListener('error',()=>{
  if(!img.hidden){delete shots[rows[current].id];img.hidden=true;placeholder.hidden=false;labels();}
});
for(const row of rows){
  const details=row.querySelector('details');
  const summary=details.querySelector('summary');
  summary.addEventListener('click',event=>{
    if(reduced.matches || !details.animate) return;
    event.preventDefault();
    const start=details.getBoundingClientRect().height;
    const opening=motion ? !motion.opening : !details.open;
    motion?.cancel();
    details.open=true;
    const end=(opening?details:summary).getBoundingClientRect().height;
    const animation=details.animate([{height:start+'px'},{height:end+'px'}],
      {duration:340,easing:'cubic-bezier(.25,.75,.25,1)'});
    motion=animation;
    animation.opening=opening;
    animation.onfinish=()=>{
      if(motion!==animation)return;
      details.open=opening; motion=null; queue();
    };
    animation.oncancel=()=>{if(motion===animation)motion=null;};
  });
}
spread.addEventListener('keydown',e=>{
  if(e.altKey||e.metaKey||e.ctrlKey||!['ArrowLeft','ArrowRight'].includes(e.key))return;
  e.preventDefault();
  const step=e.key==='ArrowRight'?1:-1;
  const fromMarker=markers.includes(e.target);
  select(wrap(current+step),step);
  if(fromMarker)markers[current].focus({preventScroll:true});
});
let touch;
stage.addEventListener('touchstart',e=>{touch=e.touches.length===1?e.touches[0]:null;},{passive:true});
stage.addEventListener('touchcancel',()=>{touch=null;});
stage.addEventListener('touchend',e=>{
  if(!touch)return;
  const dx=e.changedTouches[0].clientX-touch.clientX;
  const dy=e.changedTouches[0].clientY-touch.clientY;
  touch=null;
  if(Math.abs(dx)>45 && Math.abs(dx)>1.6*Math.abs(dy)){
    const step=dx<0?1:-1;
    select(wrap(current+step),step);
  }
},{passive:true});
for(const b of document.querySelectorAll('[data-language]'))b.addEventListener('click',labels);
function route(){
  const i=byHash();
  if(i>=0){
    select(i,0,true);
    spread.scrollIntoView({block:'start',behavior:'instant'});
  } else if(current<0)select(0,0);
}
window.addEventListener('hashchange',route);
route();
