'use strict';
// Included only in personal packages, never in the official edition.
(()=>{
 const root='https://github.com/dakulefsky/otzaria-plugin-center';
 const endpoint='https://api.github.com/repos/dakulefsky/otzaria-plugin-center/releases?per_page=20';
 const current='__PERSONAL_TAG__';
 let dialog;
 document.addEventListener('keydown',e=>{
  if(!e.ctrlKey||!e.shiftKey||e.altKey||e.code!=='KeyU'||e.repeat)return;
  e.preventDefault();
  if(dialog?.open){dialog.close();return}
  if(!dialog){
   dialog=document.createElement('dialog');dialog.dir='rtl';dialog.style.cssText='max-width:90%;width:420px;padding:20px;border:1px solid currentColor;border-radius:8px;background:Canvas;color:CanvasText';
   const heading=document.createElement('h2');heading.textContent='עדכונים אישיים';
   const status=document.createElement('p');status.setAttribute('role','status');status.textContent='גרסה אישית — GitHub';
   const link=document.createElement('a');link.href=root+'/releases';link.target='_blank';link.rel='noopener noreferrer';link.textContent='פתיחת דף ההורדות';
   const check=document.createElement('button');check.textContent='בדיקת עדכונים';
   const close=document.createElement('button');close.textContent='סגור';close.onclick=()=>dialog.close();
   check.onclick=async()=>{
    check.disabled=true;status.textContent='בודק עדכונים…';link.href=root+'/releases';
    try{
     let body='',ok=false;
     for await(const c of window.Otzaria.call('network.fetchStream',{url:endpoint,method:'GET',timeoutMs:15000})){
      if(c.type==='response')ok=c.ok;
      if(c.type==='data'){body+=c.body;if(body.length>2000000)throw Error('response too large')}
     }
     if(!ok)throw Error('network');
     const releases=JSON.parse(body);
     const latest=releases.find(r=>!r.draft&&/^personal-v[0-9.]+-[a-f0-9]{12}$/.test(r.tag_name)&&r.assets?.some(a=>a.name==='plugin-center.otzplugin'));
     if(!latest){status.textContent='לא נמצאה גרסה אישית';return}
     link.href=root+'/releases/tag/'+latest.tag_name;
     status.textContent=latest.tag_name===current?'הגרסה האישית מעודכנת':'נמצאה גרסה אישית אחרת: '+latest.tag_name+' — הורידו והתקינו באוצריא.';
    }catch{status.textContent='לא ניתן לבדוק עדכונים. אפשר לפתוח את דף ההורדות ידנית.'}
    finally{check.disabled=false}
   };
   dialog.append(heading,status,check,document.createElement('br'),link,document.createElement('br'),close);document.body.append(dialog);
  }
  dialog.showModal();
 });
})();
