const root=document.documentElement;
try{root.classList.toggle('dark',localStorage.theme==='dark')}catch{}
document.querySelector('#mode').onclick=()=>{
  root.classList.toggle('dark');
  try{localStorage.theme=root.classList.contains('dark')?'dark':'light'}catch{}
  paint();
};
const canvas=document.querySelector('canvas');
let phase=0;
function paint(){
 if(!canvas)return;
 const ctx=canvas.getContext('2d');
 ctx.clearRect(0,0,700,400);
 ctx.fillStyle=getComputedStyle(root).getPropertyValue('--blue');
 // Sample the logistic map after initial transients have decayed.
 for(let i=0;i<690;i++){
   let r=2.55+1.448*i/690,x=.37;
   for(let n=0;n<140;n++) x=r*x*(1-x);
   const glow=Math.exp(-(((i-(phase%920)+100)/34)**2));
   ctx.globalAlpha=i<482?.17:.29+.3*glow;
   if(glow>.01 && i<482){
     ctx.globalAlpha=.32*glow;
     for(let k=0;k<8;k++){
       x=r*x*(1-x);
       ctx.fillRect(i+4,377-360*x,2,9);
     }
     ctx.globalAlpha=.17;
   }
   for(let n=0;n<52;n++){
     x=r*x*(1-x);
     let y=380-360*x;
     ctx.fillRect(i+4,y,2,canvas.clientWidth<150?5:2.6);
   }
 }
}
if(canvas){
 canvas.width=700;canvas.height=400;
 const control=document.querySelector('#play');
 let running=!matchMedia('(prefers-reduced-motion: reduce)').matches,visible=true;
 function update(){control.setAttribute('aria-label',running?'Pause animation':'Play animation')}
 control.onclick=()=>{running=!running;update()};
 update();paint();
 new IntersectionObserver(([e])=>visible=e.isIntersecting).observe(canvas);
 setInterval(()=>{if(running&&visible&&!document.hidden){phase+=5;paint()}},55);
}
