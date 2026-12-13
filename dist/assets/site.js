'use strict';
const one=(s,el=document)=>el.querySelector(s);
const all=(s,el=document)=>[...el.querySelectorAll(s)];
const reduce=matchMedia('(prefers-reduced-motion: reduce)');
const burger=one('.burger'), nav=one('#navigation');
const topbar=one('.top'), cover=one('.intro'), body=document.body;
const narrow=matchMedia('(max-width:900px)');
function finishIntro(){
  document.documentElement.classList.remove('first');
  cover?.remove();
}
if(cover && document.documentElement.classList.contains('first')){
  cover.addEventListener('animationend',e=>{
    if(e.animationName!=='retire')return;
    cover.remove();
    // Allow the title and background to settle once the curtains are gone.
    setTimeout(finishIntro,1850);
  });
  for(const event of ['pointerdown','keydown','wheel','touchstart']) window.addEventListener(event,finishIntro,{once:true,passive:true});
}
function menu(on){
  body.classList.toggle('menu-open',on);
  burger.setAttribute('aria-expanded',on);
  burger.setAttribute('aria-label',on?'Menu sluiten':'Menu openen');
  for(const el of all('main,footer,.cta,.call-short'))el.inert=on;
  if(on) requestAnimationFrame(()=>{if(body.classList.contains('menu-open'))one('a',nav).focus({preventScroll:true})});
}
burger.onclick=()=>menu(!body.classList.contains('menu-open'));
document.addEventListener('keydown',e=>{
  if(e.key==='Escape'&&body.classList.contains('menu-open')){menu(false);burger.focus({preventScroll:true})}
});
narrow.onchange=()=>menu(false);
nav.addEventListener('click',e=>{if(e.target.closest('a'))menu(false)});
window.addEventListener('pageshow',()=>menu(false));
let last=window.scrollY,queued=false;
const coverPhotos=one('.hero-pics');
function trackScroll(){
  const y=Math.max(0,window.scrollY);
  queued=false;
  if(body.classList.contains('menu-open')||one('dialog[open]'))return;
  const docked=y>Math.max(180,innerHeight*.32);
  if(docked!==topbar.classList.contains('docked')){
    topbar.classList.toggle('docked',docked);
    body.classList.toggle('pinned',docked);
    topbar.classList.remove('show');
  }
  if(Math.abs(y-last)>6){
    topbar.classList.toggle('show',docked&&y<last);
    last=y;
  }
  if(coverPhotos&&!reduce.matches&&y<innerHeight*1.5){
    coverPhotos.style.transform='translate3d(0,'+(y*.115).toFixed(2)+'px,0)';
  }
}
window.addEventListener('scroll',()=>{if(!queued){queued=true;requestAnimationFrame(trackScroll)}},{passive:true});
window.addEventListener('pageshow',trackScroll);
if(!reduce.matches&&'IntersectionObserver' in window){
  const reveal=new IntersectionObserver(entries=>{
    for(const entry of entries) if(entry.isIntersecting){
      if(entry.boundingClientRect.top>innerHeight*.6){
        const el=entry.target;
        el.animate([{opacity:.28,transform:'translateY(24px)'},{opacity:1,transform:'translateY(0)'}],{duration:690,easing:'cubic-bezier(.2,.7,.2,1)'});
        const frame=el.matches('.frame')?el:one('.frame',el);
        if(frame)frame.animate([{clipPath:'inset(0 0 16% 0)'},{clipPath:'inset(0 0 0 0)'}],{duration:870,easing:'cubic-bezier(.2,.7,.2,1)'});
      }
      reveal.unobserve(entry.target);
    }
  },{rootMargin:'0px 0px -3% 0px'});
  all('[data-rise]').forEach(el=>reveal.observe(el));
}
function snap(n,size){return (n+size)%size}
function setup(el,step){
  if(one('.prev',el))one('.prev',el).onclick=()=>step(-1);
  if(one('.next',el))one('.next',el).onclick=()=>step(1);
  let start;
  el.addEventListener('touchstart',ev=>{
    start=ev.touches.length===1?ev.touches[0]:null;
  },{passive:true});
  el.addEventListener('touchend',ev=>{
    if(!start||ev.touches.length)return;
    const dx=start.clientX-ev.changedTouches[0].clientX;
    const dy=start.clientY-ev.changedTouches[0].clientY;
    if(Math.abs(dx)>55&&Math.abs(dx)>1.65*Math.abs(dy))step(dx>0?1:-1);
    start=null;
  });
  el.onkeydown=e=>{
    if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();step(e.key==='ArrowRight'?1:-1)}
  };
}
const hero=one('.hero');
if(hero){
  const slides=all('.slide',hero);
  let active=0;
  setup(hero,step=>{
    active=snap(active+step,slides.length);
    slides.forEach((s,i)=>{s.classList.toggle('selected',i===active);s.setAttribute('aria-hidden',i!==active)});
    const chosen=slides[active];
    const label=one('.shot-title a');
    label.href='/realisaties/'+chosen.dataset.slug+'/';
    label.textContent=chosen.dataset.title;
    if(!reduce.matches){
      chosen.animate([{clipPath:step>0?'inset(0 0 0 100%)':'inset(0 100% 0 0)'},{clipPath:'inset(0)'}],{duration:840,easing:'cubic-bezier(.2,.68,.2,1)'});
      label.animate([{transform:'translateY(6px)',opacity:0},{transform:'none',opacity:1}],{duration:480});
    }
    one('.num',hero).textContent=String(active+1).padStart(2,'0');
    one('.track i',hero).style.transform='scaleX('+((active+1)/slides.length)+')';
    one('.sr',hero).textContent=(active+1)+' van '+slides.length+'. '+one('img',slides[active]).alt;
  });
  const featured=one('.expert-frame');
  const pictures=new Map([['22',one('img',featured)]]);
  const preview=id=>{
    if(narrow.matches)return;
    if(!pictures.has(id)){
      const pic=new Image();
      pic.alt='';
      pic.src='/assets/werk/'+id+'.webp';
      pictures.set(id,pic);
      featured.append(pic);
    }
    pictures.forEach((pic,k)=>{if(k!=='22')pic.style.opacity=k===id?1:0});
  };
  all('.row').forEach(row=>{row.addEventListener('mouseenter',()=>preview(row.dataset.img));row.addEventListener('focus',()=>preview(row.dataset.img))});
  one('.list').addEventListener('mouseleave',()=>preview('22'));
}
const params=new URLSearchParams(location.search);
if(one('.studies')){
  const choices=all('[data-pick]'),studies=all('[data-study]'),book=one('.studies');
  let chosen=0;
  book.classList.add('active');
  function choose(i,update){
    chosen=snap(i,studies.length);
    choices.forEach((choice,n)=>{
      if(n===chosen)choice.setAttribute('aria-current','true');
      else choice.removeAttribute('aria-current');
      studies[n].hidden=n!==chosen;
    });
    if(update){
      history.replaceState(null,'',choices[chosen].href);
      if(!reduce.matches){
        const study=studies[chosen],curve='cubic-bezier(.22,.7,.2,1)';
        one('.study-photo img',study).animate([{transform:'scale(1.075)',opacity:.6},{transform:'scale(1)',opacity:1}],{duration:680,easing:curve});
        one('.study-text',study).animate([{opacity:0,transform:'translateY(10px)'},{opacity:1,transform:'none'}],{duration:450,easing:curve});
        all('li i',study).forEach((el,k)=>el.animate([{transform:'scaleX(0)'},{transform:'scaleX(1)'}],{duration:380,delay:k*90,easing:curve,fill:'backwards'}));
      }
    }
  }
  choose(Math.max(0,choices.findIndex(el=>el.dataset.pick===params.get('palet'))),false);
  choices.forEach((choice,i)=>{
    choice.addEventListener('click',e=>{
      if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
      e.preventDefault();choose(i,true);
    });
    choice.onkeydown=e=>{
      if(!['ArrowLeft','ArrowRight'].includes(e.key))return;
      e.preventDefault();choose(i+(e.key==='ArrowRight'?1:-1),true);
      choices[chosen].focus({preventScroll:true});
    };
  });
  setup(book,step=>choose(chosen+step,true));
}
if(one('.portfolio')){
  const filters=all('.filter'),tiles=all('.portfolio .tile');
  const apply=(cat,save)=>{
    filters.forEach(f=>f.setAttribute('aria-pressed',f.dataset.category===cat));
    let found=0;
    for(const tile of tiles){
      tile.hidden=cat!=='Alle'&&tile.dataset.filter!==cat;
      if(!tile.hidden){
        if(!reduce.matches&&save)tile.animate([{opacity:.15,transform:'translateY(10px)'},{opacity:1,transform:'none'}],{duration:440,delay:Math.min(found,3)*55,fill:'backwards',easing:'ease-out'});
        found++;
      }
    }
    one('.result').textContent=found+(found===1?' reeks':' reeksen');
    if(save)history.replaceState(null,'',location.pathname+(cat==='Alle'?'':'?soort='+encodeURIComponent(cat)));
  };
  filters.forEach(f=>f.onclick=()=>apply(f.dataset.category,true));
  if(filters.some(f=>f.dataset.category===params.get('soort')))apply(params.get('soort'),false);
}
const light=one('#gallery');
if(light){
  const items=all('.zoom'),picture=one('.big img');
  let i=0;
  function show(n){
    i=snap(n,items.length);
    const img=one('img',items[i]);
    picture.alt=img.alt;
    picture.src=img.src;
    one('.legend span').textContent=(i+1)+' / '+items.length+'　'+img.alt;
    if(!reduce.matches) picture.animate([{opacity:.35,transform:'scale(.985)'},{opacity:1,transform:'scale(1)'}],{duration:320});
  }
  setup(light,step=>show(i+step));
  items.forEach((item,n)=>item.onclick=()=>{light.showModal();show(n)});
  one('.open-lead').onclick=()=>{light.showModal();show(0)};
  one('.close',light).onclick=()=>light.close();
  light.addEventListener('click',e=>{if(e.target===one('.big'))light.close()});
}
const form=one('#aanvraag');
if(form){
  form.hidden=false;
  const fields=form.elements;
  const projects=JSON.parse(form.dataset.projects);
  const preset=params.get('dienst'),from=params.get('inspiratie');
  if(preset&&all('option',form).some(o=>o.value===preset))fields.dienst.value=preset;
  if(from&&Object.hasOwn(projects,from)){
    fields.vraag.value=preset==='kleuradvies'
      ?'Het kleurenpalet van “'+projects[from]+'” spreekt me aan. Welke tinten zouden in mijn ruimte passen?'
      :'De reeks “'+projects[from]+'” spreekt me aan. Ik wil graag een gelijkaardige afwerking bespreken.';
  }
  let message='';
  form.addEventListener('input',e=>{if(e.target.setCustomValidity)e.target.setCustomValidity('');one('.fallback').hidden=true});
  form.onsubmit=e=>{
    e.preventDefault();
    for(const item of [fields.naam,fields.stad,fields.vraag]){
      if(!item.value.trim()){item.setCustomValidity('Vul dit veld even in.');item.reportValidity();return}
    }
    const kind=fields.dienst.selectedOptions[0].textContent;
    const title='Projectaanvraag in '+fields.stad.value.trim();
    message=['Dag Isabelle,','','Ik wil graag een offerte voor mijn project in '+fields.stad.value.trim()+'.','Soort werk: '+kind,'',fields.vraag.value.trim(),'','Vriendelijke groeten,',fields.naam.value.trim()].join('\n');
    const encoded=encodeURIComponent(message);
    one('.fallback').hidden=false;
    one('.copy').textContent='Kopieer je bericht';
    if(e.submitter?.value==='whatsapp')window.open('https://wa.me/32474655064?text='+encoded,'_blank','noopener,noreferrer');
    else location.href='mailto:info@isabelleheyse.be?subject='+encodeURIComponent(title)+'&body='+encoded;
  };
  one('.copy').onclick=async()=>{
    try{await navigator.clipboard.writeText(message);one('.copy').textContent='Bericht gekopieerd'}
    catch{
      const a=document.createElement('textarea');a.readOnly=true;a.value=message;a.setAttribute('aria-label','Kopieer je bericht');one('.fallback').append(a);a.select()
    }
  };
}
