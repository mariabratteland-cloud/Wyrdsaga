/* DEMO ONLY: a made-up saga for design work. Nothing is saved, and real sagas on this device are never read or changed.
   demo.html?screen=story|hero|party|quests|gear|people|family|compass|saga|lore|battle|menu|start|create&mode=dark|light */
(()=>{
  const q=new URLSearchParams(location.search),screen=q.get('screen')||'story',mode=q.get('mode')==='light'?'light':'dark';
  const mem={'wyrdsaga.mode':mode};
  if(screen!=='create'){const s=JSON.parse(JSON.stringify(screen==='battle'?DEMO.battle:DEMO.calm));mem['wyrdsaga.saves']=JSON.stringify({[s.id]:s})}
  const store={getItem:k=>k in mem?mem[k]:null,setItem:(k,v)=>{mem[k]=String(v)},removeItem:k=>{delete mem[k]},clear:()=>{},key:i=>Object.keys(mem)[i]||null,get length(){return Object.keys(mem).length}};
  Object.defineProperty(window,'localStorage',{value:store});
  Object.defineProperty(window,'indexedDB',{value:{open(){throw new Error('demo')}}});
  const reply=()=>DEMO.text+'\n@@@\n'+JSON.stringify(DEMO.reply);
  const sample=Object.assign(async(p,o)=>{const t=reply();if(o&&o.onText)o.onText({text:t,delta:t});return{text:t,truncated:false}},{json:async()=>{throw new Error('demo')}});
  window.claude={use:async n=>n==='sample'?sample:null};
  addEventListener('load',()=>setTimeout(()=>{
    const $=s=>document.querySelector(s);
    if(screen==='start')return;
    if(screen==='create')return $('#bNew').click();
    $('#saves [data-load]').click();
    setTimeout(()=>{
      if(screen==='menu')$('#bMenu').click();
      else if(screen!=='story'&&screen!=='battle'){const b=$('#tabs [data-t="'+screen[0].toUpperCase()+screen.slice(1)+'"]');if(b)b.click()}
      document.documentElement.dataset.ready='1';
    },400);
  },300));
})();
