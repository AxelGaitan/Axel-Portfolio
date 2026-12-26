'use strict';
function initContact({protocol=location.protocol, send=globalThis.fetch.bind(globalThis)}={}) {
 const form=document.getElementById('contact-form'), submit=document.getElementById('contact-submit'), status=document.getElementById('contact-status'), mode=document.querySelector('#contact-mode [data-en]');
 const config=globalThis.AG_CONTACT||{};
 const endpoint=typeof config.endpoint==='string'&&/^https:\/\/formspree\.io\/f\/[A-Za-z0-9]+$/.test(config.endpoint)?config.endpoint:'';
 const isWeb=protocol==='https:'||protocol==='http:';
 const enabled=!!endpoint&&isWeb;
 const publicEmail=typeof config.publicEmail==='string'&&/^[^\s@?&#]+@[^\s@?&#]+\.[^\s@?&#]+$/.test(config.publicEmail)?config.publicEmail:'';
 const email=document.getElementById('contact-email');
 const emailLabel=email.querySelector('[data-en]');
 const messages={
  preview:['Preview only — no message was sent. You can contact me via LinkedIn.','Vista previa: no se envió ningún mensaje. Podés contactarme por LinkedIn.'],
  sending:['Sending your message…','Enviando tu mensaje…'],
  success:['Your message was accepted for delivery. Thank you for getting in touch.','Tu mensaje fue aceptado para su envío. Gracias por contactarme.'],
  failure:['Your message could not be confirmed. Your text is still here; try again or contact me via LinkedIn.','No se pudo confirmar el envío. Tu texto sigue aquí; intentá de nuevo o contactame por LinkedIn.']
 };
 let state='', busy=false;
 function lang(){return document.documentElement.lang==='es'?1:0}
 function render(){status.textContent=state?messages[state][lang()]:'';status.dataset.state=state;submit.disabled=busy;submit.setAttribute('aria-busy',String(busy));}
 if(enabled){form.action=endpoint;mode.dataset.en='Direct inquiry · email notifications enabled by the form owner.';mode.dataset.es='Consulta directa · notificaciones por correo habilitadas por el titular.';mode.textContent=mode.dataset[document.documentElement.lang];}
 if(publicEmail&&isWeb){email.href='mailto:'+publicEmail;emailLabel.dataset.en='Email me';emailLabel.dataset.es='Enviame un email';emailLabel.textContent=emailLabel.dataset[document.documentElement.lang];}
 form.addEventListener('submit',async event=>{
  event.preventDefault();
  if(busy||!form.reportValidity())return;
  if(!enabled){state='preview';render();return;}
  const data=new FormData(form);
  if(!String(data.get('name')).trim()||String(data.get('message')).trim().length<10){state='failure';render();return;}
  busy=true;state='sending';render();
  const controller=new AbortController();const timeout=setTimeout(()=>controller.abort(),15000);
  try{
   const response=await send(endpoint,{method:'POST',body:data,headers:{Accept:'application/json'},signal:controller.signal,credentials:'omit',redirect:'error',referrerPolicy:'strict-origin-when-cross-origin'});
   const result=await response.json();
   if(!response.ok||result.ok!==true)throw new Error('Submission not confirmed');
   form.reset();state='success';
  }catch{state='failure';}finally{clearTimeout(timeout);busy=false;render();}
 });
 for(const button of document.querySelectorAll('[data-language]'))button.addEventListener('click',render);
 render();
}
initContact();
