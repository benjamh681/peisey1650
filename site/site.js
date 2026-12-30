const $=i=>document.getElementById(i),calme=matchMedia('(prefers-reduced-motion:reduce)').matches,EN=document.documentElement.lang==='en';
/* sais : l'élément qui porte la saison affichée, data-s="hiver" ou "ete" */
const hero=$('accueil'),sais=document.querySelector('[data-s]');

/* en-tête et menu */
const oTop=new IntersectionObserver(e=>$('top').classList.toggle('on',!e[0].isIntersecting),{rootMargin:'-90px 0px 0px'});oTop.observe(hero);
$('menu').addEventListener('click',e=>{if(e.target.tagName==='A')$('menu').open=false});

/* flocons l'hiver, pollen doré l'été */
const neige=(c,n,ete)=>{
  if(calme)return;
  const x=c.getContext('2d');let W,H,vu=false,op=ete===2?0:1,t0=0;
  const p=Array.from({length:n},()=>({x:Math.random(),y:Math.random(),z:.25+Math.random()*.75,a:Math.random()*6.3}));
  const dim=()=>{const d=Math.min(devicePixelRatio||1,2);W=c.clientWidth;H=c.clientHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0)};
  const oDim=new ResizeObserver(dim);oDim.observe(c);dim();
  const pas=t=>{
    if(!vu)return;const dt=Math.min(50,t-t0)/1000;t0=t;const e=ete===2||ete&&sais.dataset.s==='ete';op+=((e?0:1)-op)*dt*1.4;
    x.clearRect(0,0,W,H);
    for(const f of p){f.a+=dt*.5;f.y+=dt*(.018+.05*f.z)*(op*1.35-.35);f.x+=dt*.012*Math.sin(f.a);if(f.y>1.03)f.y=-.03;if(f.y<-.04)f.y=1.02;
      x.globalAlpha=(.25+.6*f.z)*(.35+.65*op);x.fillStyle=op>.5?'#fff':'#ffe9a8';x.beginPath();x.arc(f.x*W,f.y*H,(.8+2.5*f.z)*(.55+.45*op),0,6.3);x.fill()}
    requestAnimationFrame(pas)};
  const oVu=new IntersectionObserver(e=>{const v=e[0].isIntersecting;if(v&&!vu){vu=true;t0=performance.now();requestAnimationFrame(pas)}else if(!v)vu=false});oVu.observe(c)};
