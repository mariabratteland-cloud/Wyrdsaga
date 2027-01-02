/* what the hero does adds up: marks, bad ways out, what comes of them, and putting it right. node deeds.js [prefix for pictures] */
const {chromium}=require('playwright'),O=process.argv[2]||'';(async()=>{const b=await chromium.launch();let bad=0;const ok=(c,t)=>{if(!c)bad++;console.log((c?'ok  ':'BAD ')+t)};
await Promise.all([[390,844],[840,900]].map(async([w,h])=>{const p=await b.newPage({viewport:{width:w,height:h}}),E=[];p.on('pageerror',e=>E.push(e.message));await p.goto('file:///tmp/tcopy/index.html');await p.waitForTimeout(300);
await p.evaluate(()=>{openTown(HP);const t=autoGet();if(t)play(t);else document.querySelector('#nw')?.click();flags.add('ho_start_done');W.day=5;W.food=5;W.part=0;H.silver=50});
const r=await p.evaluate(()=>{const o=[],bad=[],base=JSON.stringify(W),F0=[...flags],q=x=>document.querySelector(x),opt=()=>[...document.querySelectorAll('[data-i]')],pos={};
 const reset=()=>{W=JSON.parse(base);flags.clear();F0.forEach(f=>flags.add(f));H.silver=50;H.hp=maxhp()};
 const wait_=w=>{for(let i=0;i<40;i++){const t=q('#m').innerText;if(/undefined|NaN|\{|\}|null/.test(t))bad.push('text '+w+t.slice(0,150));if(document.documentElement.scrollWidth>innerWidth)bad.push('wide '+w);if(!q('#n'))break;q('#n').click()}};
 const Q=HP.scenes.filter(s=>/^ho_q_/.test(s.id)&&!/^ho_q_f?$/.test(s.id)),D=HP.scenes.filter(s=>/^ho_d_(?!en_)/.test(s.id));let n=0,m=0,right=0,hint=0;
 for(const s of Q){reset();scene(s);wait_(s.id);const C=S.steps.a.choices;C.forEach((c,i)=>{if(c.bad)pos[i]=(pos[i]||0)+1;if(c.mark==null)bad.push('no mark '+s.id+c.t)});if(C.filter(c=>c.bad).length!==2)bad.push('not two '+s.id);
  for(let i=0;i<C.length;i++)for(const luck of C[i].roll?[.99,0.01]:[.5]){reset();scene(s);wait_(s.id);const c=S.steps.a.choices[i],R=Math.random;Math.random=()=>luck;opt()[i].click();Math.random=R;wait_(s.id+i);n++;if(!flags.has(s.id+'_done'))bad.push('not done '+s.id+i);if(deeds().n!==1||deeds().s!==c.mark||(c.mark&&deeds()[c.th]!==c.mark))bad.push('count '+s.id+i+JSON.stringify(deeds()));
   const f=[...flags].filter(x=>/^ho_(bad|good)_/.test(x)||x==='ho_fire_home');if(!!c.bad!==f.some(x=>/bad/.test(x)))bad.push('flag '+s.id+i+f);if(c.bad&&!W.qend[s.id+'_done'])bad.push('quest text '+s.id);if(c.bad&&W.log.filter(x=>x.d===W.day).length!==1)bad.push('log '+s.id+JSON.stringify(W.log.slice(-2)));
   if(!f.length)continue;q('#x').click();const keep=autoGet().flags;if(!f.every(x=>keep.includes(x)))bad.push('not saved '+f);
   const d=D.find(d=>d.needs.flags.includes(f[0]));if(!d){bad.push('nothing comes of '+f);continue}
   W.season='summer';if(block(d)!=='no')bad.push('too early '+d.id);W.day+=8;W.part=0;let y=block(d);if(y&&/evening/.test(y)){W.part=2;y=block(d)}if(y){bad.push('does not come '+d.id+y);continue}
   const z=JSON.stringify(W),zf=[...flags];place(d.at,'do');if(!q('[data-v=do]').innerText.includes(d.label))bad.push('not in the list '+d.id);
   for(let j=0;j<2;j++){W=JSON.parse(z);flags.clear();zf.forEach(x=>flags.add(x));H.silver=50;scene(d);wait_(d.id);if(!cur[d.who])bad.push('no picture '+d.who);opt()[j].click();wait_(d.id+j);m++;q('#x').click();if(block(d)!=='no')bad.push('comes again '+d.id);const b_=/bad/.test(f[0]);if(b_&&flags.has(f[0])!==!!j)bad.push('put right '+d.id+j);if(b_&&!j)right++;if(b_&&deeds().n!==2)bad.push('not counted '+d.id)}}}
 // the big scenes: every marked way out counts once, and what comes of the bad ones can be put right
 let big=0;const seen=new Set();for(const s of HP.scenes.filter(s=>/^ho_/.test(s.id)&&!/^ho_([qdw]|qr|fr|dw)_/.test(s.id)))for(const k in s.steps){const go=()=>{reset();(s.needs?.flags||[]).forEach(f=>flags.add(f));flags.add('ho_with_ylva');flags.add('ho_engaged');W.partner=W.partner||'ylva';scene(s);S.steps[k]&&step(k);wait_(s.id+k)};
   if(s.id+k!=='ho_weddingrun'&&!s.steps[k].choices.some(c=>/^(ho_bad_|ho_good_own|ho_good_bog_p)/.test((c.win?.effects.flags||[]).join())||(c.win?.effects.flags||[]).some(f=>/^ho_bad_/.test(f))))continue;go();
   const C=S.steps[k].choices;for(let i=0;i<C.length;i++){const f=(C[i].win?.effects.flags||[]).find(f=>/^ho_bad_/.test(f));if(!f||C[i].roll)continue;go();const o_=q(`[data-i="${i}"]`);if(!o_){bad.push('no button '+s.id+k+i);continue}const n0=deeds().n;o_.click();wait_(s.id+k+i);big++;if(!flags.has(f)||deeds().n!==n0+1)bad.push('big '+f+JSON.stringify(deeds()));
    const d=D.find(d=>d.needs.flags.includes(f));if(!d){bad.push('nothing comes of '+f);continue}if(seen.has(f))continue;seen.add(f);
    flags.add(s.id+'_done');W.seen=W.seen||{};const pre=JSON.stringify(W),pf=[...flags];
    for(let j=0;j<2;j++){W=JSON.parse(pre);flags.clear();pf.forEach(x=>flags.add(x));H.silver=50;H.gear=[...(H.gear||[])];scene(d);wait_(d.id);if(d.who&&!cur[d.who])bad.push('no picture '+d.who);const g0=(H.gear||[]).length;opt()[j].click();wait_(d.id+j);m++;if(flags.has(f)!==!!j)bad.push('put right '+d.id+j);q('#x')?.click()}}}
 // Mimir's well and the quest list
 reset();W.cheats={sight:1};scene(Q[0]);wait_('sight');hint=[...document.querySelectorAll('#ch small')].filter(x=>/cost you later|remember it well/.test(x.innerText)).length;
 // leaving in the middle does not count
 reset();scene(Q[0]);wait_('l');opt()[0].click();wait_('l');const mid=deeds().n;
 return{n,m,right,big,back:seen.size,D:D.length,hint,mid,pos,bad:[...new Set(bad)].slice(0,12)}});
ok(!r.bad.length&&r.D===62&&r.big===30&&r.back===30&&r.hint>3,w+' '+JSON.stringify(r));
if(O){for(const[id,f]of[['ho_q_dice',''],['ho_d_bad_q_dice',1],['ho_d_good_q_scare',1],["ho_d_bad_front_row",1],["ho_d_bad_dairy_axe",1]]){await p.evaluate(([id])=>{W.part=0;W.cheats={};scene(HP.scenes.find(s=>s.id===id));for(let i=0;i<30&&document.querySelector('#n');i++)document.querySelector('#n').click()},[id]);await p.waitForTimeout(500);await p.screenshot({path:`${O}${id}_${w}.png`,fullPage:true})}
 await p.evaluate(()=>{const i=S.steps.a.choices.length;document.querySelectorAll('[data-i]')[0].click()});await p.waitForTimeout(400);await p.screenshot({path:`${O}ans_${w}.png`})}
ok(!E.length,w+' no errors '+E.slice(0,3))}));await b.close();console.log(bad?bad+' BAD':'all ok');process.exit(bad?1:0)})();
