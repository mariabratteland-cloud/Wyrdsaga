/* ideas A, C and E: tasks, quarrels, best friends, what comes of them, friendships between others, and the forgotten friend. node bygd.js [prefix for pictures] */
const {chromium}=require('playwright'),O=process.argv[2]||'';(async()=>{const b=await chromium.launch();let bad=0;const ok=(c,t)=>{if(!c)bad++;console.log((c?'ok  ':'BAD ')+t)};
await Promise.all([[390,844],[840,900]].map(async([w,h])=>{const p=await b.newPage({viewport:{width:w,height:h}}),E=[];p.on('pageerror',e=>E.push(e.message));await p.goto('file:///tmp/tcopy/index.html');await p.waitForTimeout(300);
await p.evaluate(()=>{openTown(HP);const t=autoGet();if(t)play(t);else document.querySelector('#nw')?.click();flags.add('ho_start_done');W.day=5;W.food=5;W.part=0;H.silver=50});
const r=await p.evaluate(()=>{const bad=[],base=JSON.stringify(W),F0=[...flags],q=x=>document.querySelector(x),T=(o,t)=>{if(!o&&bad.length<20)bad.push(t)},st={};
 const reset=()=>{W=JSON.parse(base);flags.clear();F0.forEach(f=>flags.add(f));H.silver=50;H.hp=maxhp();H.gear=[]};
 const wait_=w=>{for(let i=0;i<50;i++){const t=q('#m').innerText;if(/undefined|NaN|\{|\}|null/.test(t))T(0,'text '+w+t.slice(0,150));if(document.documentElement.scrollWidth>innerWidth)T(0,'wide '+w);if(!q('#n'))break;q('#n').click()}};
 const N=HP.scenes.filter(s=>/^ho_(w|qr|fr)_/.test(s.id)),D=HP.scenes.filter(s=>/^ho_dw_/.test(s.id));st.N=N.length;st.D=D.length;
 T(N.filter(s=>!/_done$/.test((s.needs.flags||[]).filter(f=>/^ho_(w|qr)_/.test(f))[0]||'x')&&!(s.needs.flags||[]).some(f=>/^ho_(w|qr)_/.test(f))).every(s=>BGO.includes(s.id)),'a first scene is not in the list');T(BGO.every(id=>N.some(s=>s.id===id)),'unknown in BGO');
 const mark=c=>c.mark==null?'?':c.mark;let ways=0,alts=0,echo=0;
 for(const s of N)for(const k in s.steps){const A=[null,...(s.steps[k].alt||[]).map(a=>a.flag)];
  for(const a of A){const go=()=>{reset();(s.needs.flags||[]).forEach(f=>flags.add(f));if(a)flags.add(a);scene(s);if(S.k!==k)step(k);wait_(s.id+k)};go();if(a)alts++;if(s.who&&!cur[s.who])T(0,'no picture '+s.id+s.who);
   const C=S.steps[k].choices;for(let i=0;i<C.length;i++)for(const luck of C[i].roll?[.99,.01]:[.5]){go();const c=S.steps[k].choices[i],R=Math.random,n0=deeds().n,b0=q(`[data-i="${i}"]`);if(!b0){T(0,'no button '+s.id+k+i);continue}Math.random=()=>luck;b0.click();Math.random=R;wait_(s.id+k+i);ways++;
    T(deeds().n===n0+(c.mark!=null),'count '+s.id+k+i);if(c.mark==null)T(0,'no mark '+s.id+c.t);
    if(!q('#x')){T(S.k!==k,'stuck '+s.id+k+i);continue}
    const g=[...flags].filter(f=>/^ho_(good|bad)_/.test(f)&&!(s.needs.flags||[]).includes(f));T(!!c.bad===g.some(f=>/_bad_/.test(f)),'bad flag '+s.id+i);q('#x').click();T(block(s)==='no'||block(s)==='You have done this today'&&0,'comes again '+s.id+k+i+block(s));
    if(a||!g.length)continue;const d=D.find(d=>d.needs.flags.includes(g[0]));if(/_qr_/.test(g[0])){const x=g[0].split('_qr_')[1];T(flags.has('ho_qr_'+x+(/_bad_/.test(g[0])?'_apart':'_friends')),'friends or not '+g);continue}if(!d){T(0,'nothing comes of '+g);continue}
    W.season='summer';T(block(d)==='no','too early '+d.id);W.day+=8;W.part=0;let y=block(d);if(y)T(0,'does not come '+d.id+y);const z=JSON.stringify(W),zf=[...flags];
    for(let j=0;j<2;j++){W=JSON.parse(z);flags.clear();zf.forEach(x=>flags.add(x));H.silver=50;scene(d);wait_(d.id);T(cur[d.who],'no picture '+d.who);const t_=document.querySelectorAll('[data-i]')[j];t_.click();wait_(d.id+j);echo++;q('#x').click();T(block(d)==='no','echo again '+d.id);if(/_bad_/.test(g[0])){T(flags.has(g[0])===!!j,'put right '+d.id+j);if(/_fr_/.test(g[0]))T(flags.has('ho_best_'+g[0].split('_fr_')[1])===!j,'best '+d.id)}}}}}
 st.ways=ways;st.alts=alts;st.echo=echo;
 // greetings of the quarrels and best friends
 for(const id of['hroar','finn','ubbe','halla','bergny','vigdis']){reset();W.bond[id]=30;const G=HP.town.talks[id].greet.filter(g=>(g.needs.flags||[]).some(f=>/^ho_(qr|best)_/.test(f)));T(G.length>=2,'greet '+id);G.forEach(g=>{flags.add(g.needs.flags[0]);T(ok(g.needs,person(id)&&'well'),'greet not ok '+id)})}
 // the new stories come a few at a time
 reset();for(const id of Object.keys(HP.town.talks))W.bond[id]=20;flags.add('ho_ylva1_done');flags.add('ho_vigdis1_done');flags.add('ho_drifa_done');let most=0;for(let i=0;i<200;i++){W.day++;bgDay();const o=W.bo.filter(bgBusy);most=Math.max(most,o.length);if(W.day===6)st.d6=o.length;if(i%4===3&&o.length)flags.add(bgEnd(o[0]))}st.most=most;st.came=W.bo.length;T(most<=3&&W.bo.length===25,'pace '+most+' '+W.bo.length);
 // friendships between others
 const all=Object.keys(HP.town.talks);let see={},ask=0,tie=0;reset();flags.add('ho_qr_hroar_apart');flags.add('ho_bad_qr_hroar');flags.add('ho_qr_hroar_done');
 for(let i=0;i<900;i++){W.day++;liveDay();for(const f of bfs()){T(f.qr||[f.a,f.b].every(x=>grown(person(x))&&!isGod(x)&&!isBeing(x)&&!isAni(x)&&x!=='toste'&&x!=='bergny'),'who '+f.a+f.b)}T(bfs().length<=9,'too many');
  if(i%5===0){const ids=[...new Set(bfs().flatMap(f=>[f.a,f.b]))],id=ids[i%ids.length];if(!id)continue;W.bond[id]=Math.max(20,W.bond[id]||0);const lf=lifeTalk(id,1);if(lf)continue;const pk=bygdTalk(id,1),t=bygdTalk(id);T(!!pk===!!t,'peek '+pk);if(!t)continue;see[pk]=(see[pk]||0)+1;T(!/\{|undefined|null/.test(t.text+t.L.map(c=>c.t+c.win.text)),'words '+t.text);T(t.L.length>1,'answers');const m=t.L[0].win.effects.bf;if(m)bfDo(m);if(bfTie(id))tie++}}
 st.see=see;st.tie=tie;T(!flags.has('ho_qr_hroar_apart')&&flags.has('ho_qr_hroar_friends')&&!flags.has('ho_bad_qr_hroar'),'the quarrel was not mended');T(see.see>10&&see.ask>2,'too little');
 // the forgotten friend, and the best friend who helps, through a real talk
 reset();W.day=100;delete W.lives;W.bond.ubbe=50;W.bond.finn=20;metNow('ubbe');for(let i=0;i<12;i++){W.day++;if(i%2)metNow('finn')}T(forgotten('ubbe')==='finn','forgotten');T(!forgotten('finn'),'finn');T(/something to tell/.test(lifeHint('ubbe')),'hint');W.here='well';talk('ubbe','well');T(S.steps.hub.choices.length>=4&&cur.ubbe,'talk');wait_('j');const b0=W.bond.ubbe;q('[data-i="0"]').click();wait_('j2');T(W.bond.ubbe>b0,'mended');T(!forgotten('ubbe'),'twice');
 reset();W.day=100;metNow('ubbe');W.bond.ubbe=50;W.day+=300;metNow('finn');T(!forgotten('ubbe'),'after a long time');
 reset();W.day=100;flags.add('ho_best_halla');W.bond.halla=40;H.hp=2;W.here='pasture';talk('halla','pasture');wait_('h');q('[data-i="0"]').click();wait_('h2');T(H.hp>2,'help '+H.hp);T(/best friend/.test(bfTie('halla')),'tie');
 // children, gods and partners are never in it
 reset();flags.add('ho_with_ylva');T(!bfWho('leif')&&!bfWho('toste')&&!bfWho('ylva')&&!bfWho('odin')&&!bfWho('an_bersi'),'who not');
 return{...st,bad}});
ok(!r.bad.length&&r.N===54-0&&r.D===20,w+' '+JSON.stringify(r));
if(O)for(const[id,f]of[['ho_w_peapods_hall',''],['ho_qr_finn_3',''],['ho_dw_bad_doorhand','']]){await p.evaluate(id=>{flags.add('ho_start_done');scene(HP.scenes.find(s=>s.id===id));for(let i=0;i<30&&document.querySelector('#n');i++)document.querySelector('#n').click()},id);await p.waitForTimeout(1200);await p.screenshot({path:`${O}${id}_${w}.png`})}
ok(!E.length,w+' no errors '+E.slice(0,3))}));await b.close();console.log(bad?bad+' BAD':'all ok');process.exit(bad?1:0)})();
