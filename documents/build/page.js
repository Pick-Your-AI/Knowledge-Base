{const r=document.documentElement,b=document.getElementById('theme'),m=matchMedia('(prefers-color-scheme: dark)');
const dark=()=>r.dataset.theme?r.dataset.theme==='dark':m.matches,label=()=>{b.textContent=dark()?'Switch to light mode':'Switch to dark mode'};
try{const s=localStorage.getItem('pya-theme');if(s)r.dataset.theme=s}catch(e){}
b.onclick=()=>{r.dataset.theme=dark()?'light':'dark';try{localStorage.setItem('pya-theme',r.dataset.theme)}catch(e){}label()};m.addEventListener('change',label);label();
const u=document.querySelector('nav ul');for(const h of document.querySelectorAll('main h2[id]')){const l=document.createElement('li'),a=document.createElement('a');a.href='#'+h.id;a.textContent=h.textContent;l.append(a);u.append(l)}}
