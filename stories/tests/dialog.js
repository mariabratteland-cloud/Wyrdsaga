/* the dialogue written for each person (dialog_src.py): every greeting, topic and baby text is shown, and nothing is broken. 3rd argument = only these people, e.g. toste,ylva */
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),pre=process.argv[2];await Promise.all([[390,844],[840,900]].map(async([w,h])=>{const p=await b.newPage({viewport:{width:w,height:h}});const er=[];p.on('pageerror',e=>er.push(String(e.stack).slice(0,300)));await p.goto('file:///mnt/project-files/dnd-spill/design/scenes/tester/index.html');await p.waitForTimeout(500);
await p.evaluate(()=>{window.t_q=x=>document.querySelector(x);window.t_R=a=>a[Math.floor(Math.random()*a.length)];window.t_bad=new Set();window.t_seen={};window.t_all='';
 window.tPlay=()=>{let id=S.id;t_seen[id.split('_')[0]+(H.f[0]==='w'?' w':' m')]=(t_seen[id.split('_')[0]+(H.f[0]==='w'?' w':' m')]||0)+1;for(let g=0;g<300;g++){if(!S||S.id!==id)break;const t=m.innerText;t_all+=t;const z=t.match(/.{0,40}([{}]|undefined|null|NaN|\[object).{0,40}/);if(z)t_bad.add(id+': '+z[0]);if(t_q('#x')){t_q('#x').click();break}const c=[...document.querySelectorAll('[data-i]')];if(t_q('#n'))t_q('#n').click();else if(c.length)t_R(c).click();else throw new Error('no way on '+id+' '+t.slice(-300));if(g>298)t_bad.add('stuck '+id)}if(S)tPlay()};
 window.tSet=(f,woman,by,mar)=>{SV={};H.f=woman?'wa':'ma';H.folk=f;suggest();path='Love';wipe('ho_');wipe('ta_');W={cal:1,log:[],arc:{},food:9,rests:0,did:{},heard:[],day:5,part:0,season:'spring',bond:{[by]:40,bergny:20},facts:[],gear:[],spouse:mar?by:null,wed:5,child:null,n:0};for(const x of['ho_start_done','ho_winter_done',...(mar?['ho_married','ho_engaged','ho_'+(by==='toste'?'spouse_toste':'with_'+by)]:[])])flags.add(x);W.preg=[{by,w:woman?'hero':by,id:by,day:5,s:{}}]}});
const only=(process.argv[3]||'').split(',').filter(Boolean);
const r=await p.evaluate(only=>{const k=x=>x.replace(/\s+/g,' ').replace(/[“”"]/g,''),A=()=>k(t_all),part=t=>k(t).split(/\{[^}]*\}/).sort((a,b)=>b.length-a.length)[0].slice(0,34).trim(),never=[],D=HP.town.talks,own=LF.own;
 const P0=[...new Set([...Object.keys(own),...only])].filter(id=>!only.length||only.includes(id));
 for(const id of P0){const woman=person(id).gender!=='woman',by=id;
  /* greetings and topics */
  tSet('Mortal human',true,'rurik',false);W.preg=[];flags.add('ho_drifa_free');W.bond={bergny:20,[id]:80};t_all='';const at=D[id].where[0].at,T=D[id].topics.filter(t=>t.id.startsWith('dg_')),G=D[id].greet.filter(g=>1);
  for(const t of T){W.here=at;const x=HP.town.talks[id].topics;HP.town.talks[id].topics=[t];talk(id,at);for(let g=0;g<40&&t_q('#n');g++)t_q('#n').click();const c=[...document.querySelectorAll('[data-i]')].find(b=>b.innerText.includes(t.t));if(c){c.click();t_all+=m.innerText}else never.push('no choice '+t.id);tPlay();HP.town.talks[id].topics=x}
  for(const t of T)if(!A().includes(part(t.text)))never.push(id+' '+t.id);
  /* the wise women give advice to a hero who is carrying a child, each text once */
  if((own[id]||{}).helps){tSet('Mortal human',true,'rurik',false);W.bond={bergny:20,[id]:80};const x=pregs()[0];x.know=6;W.day=5+30*8;W.did={};t_all='';let n=0;for(;n<9;n++){W.here=at;W.part=1;talk(id,at);for(let g=0;g<40&&t_q('#n');g++)t_q('#n').click();const c=[...document.querySelectorAll('[data-i]')].find(b=>b.innerText.includes('advice about the baby'));if(!c)break;c.click();t_all+=m.innerText;tPlay()}
   for(const h of (own[id]||{}).helps)if(!A().includes(part(h.text)))never.push(id+' help '+h.text.slice(0,30));
   W.preg=[];if(helpAsk(id).length)never.push(id+' helps without a child');t_seen.helps=(t_seen.helps||0)+n}
  /* children, one after the other */
  if(person(id).age<18)continue;const B=Object.keys(own[id]||{}).filter(x=>!/^(helps|in_love|courting|hooked|wed|quarrel|over|newborn|tells_friend|not_told|father_by_other|does_not_know)$/.test(x));t_all='';if(!B.length)continue;
  for(let r=0;r<4;r++){tSet(FOLK[Math.floor(Math.random()*15)][0],woman,by,false);
   for(let c=0;c<3;c++){let n=0;for(;n<75&&(W.kids||[]).length<=c;n++){W.food=5;W.bond={[by]:0,bergny:20};if(n%9===8&&pregs()[0])pregs()[0].know&&!pregs()[0].told&&woman&&(scene(tellHim(pregs()[0])),tPlay());place('home');W.day+=3;t_q('[data-r=long]').click();if(S)tPlay()}
    if((W.kids||[]).length<=c){t_bad.add('no birth '+by);break}
    for(let n=0;n<16;n++){W.food=5;W.bond={[by]:0,bergny:20};W.day+=3;place('home');t_q('[data-r=long]').click();if(S)tPlay()}
    W.preg=[{by,w:woman?'hero':by,id:by,day:W.day,s:{}}]}}
  for(const x of B){const h=own[id][x].filter(t=>A().includes(part(t))).length;if(!h&&!/^(denies|sign)$/.test(x)&&!(x==='birth'&&LIV[id])/* the day decides, and from the second child others take over */)never.push(id+' '+x)}}
 return{bad:[...t_bad].slice(0,12),never,n:P0.length,t_seen}},only);
console.log(w,JSON.stringify(r),er.slice(0,3));
if(pre){await p.evaluate(()=>{tSet('Hulder',true,'rurik',false);W.bond.ylva=40;W.preg=[];W.here='harbour';talk('ylva','harbour')});await p.waitForTimeout(700);await p.screenshot({path:pre+w+'.png'})}
}));await b.close()})()
