/* what was changed after ChatGPT's reports 1 and 2 (28.12): children at home, Rurik and the well, refusals, gear, ages, endings that change */
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),D0='/mnt/project-files/dnd-spill/design/scenes/tester';await Promise.all([[390,844],[840,900]].map(async([w,h])=>{const p=await b.newPage({viewport:{width:w,height:h}}),bad=[],ev=(f,a)=>p.evaluate(f,a),T=(o,t)=>{if(!o)bad.push(t)};p.on('pageerror',e=>bad.push(e.message));
await p.goto('file://'+D0+'/index.html');await p.waitForTimeout(500);
await ev(()=>{H.folk='Hulder';H.f='wa';H.name='Astrid';suggest();heart='Anyone';keep();ADM=0;openTown(HP);document.querySelector('#nw').click();flags.add('ho_start_done');W.day=12;S=null;place('home');
 window.all=()=>hist.map(x=>x.t).join('\n');window.go=(id,k)=>{scene(HP.scenes.find(s=>s.id===id));if(k)step(k);return all()};
 window.R=(id,k,c,o)=>{const s=HP.scenes.find(s=>s.id===id);return s.steps[k].choices[c][o||'win']}});
/* the evening at home */
let t=await ev(()=>{W.spouse='rurik';flags.add('ho_married');S=null;const r=HP.scenes.find(s=>s.id==='ho_home_eve').steps.e1.choices[2].win;const a=outText(r);flags.add('ho_with_rurik');return[a,outText(r),go('ho_wedding','night')]});
T(!/whole household/.test(t[0]),'away without children');T(/whole household/.test(t[1]),'children still at home');T(/Tora has gone home with Oddveig/.test(t[2])&&!/undefined|\[object/.test(t[2]),'wedding '+t[2].slice(0,200));
t=await ev(()=>{W.kids=[{name:'Una',gender:'girl',day:1,by:'ylva'}];const a=go('ho_winter','guest');flags.add('ho_want_child');W.kids=[];return[a,go('ho_winter','guest')]});T(/one more child/.test(t[0]),'winter with children');T(/You two ought to have one,/.test(t[1]),'winter without');
/* no night together while the guests sleep there */
T(await ev(()=>!JSON.stringify(HP.scenes.find(s=>s.id==='ho_winter')).includes('intimacy')),'winter intimacy');
/* a no changes no bond, and time to think */
T(await ev(()=>['ho_ylva3.ring.2','ho_vigdis3.gate.2','ho_aslak3.stairs.2','ho_toste_wish.cradle.2','ho_winter.guest.2','ho_rurik3.asks.2'].every(x=>{const[a,k,c]=x.split('.');return !R(a,k,+c).effects.people})),'refusal bond');
t=await ev(()=>{W.spouse=null;flags.delete('ho_married');flags.delete('ho_rurik_wait');const a=go('ho_rurik3');const e=R('ho_rurik3','asks',2).effects;gains(e);const done=flags.has('ho_rurik3_done');const c=go('ho_rurik3');const y=S.steps.well.alt[0].choices.length;gains(R('ho_rurik3','asks',0).effects);return[a,done,c,y,flags.has('ho_rurik_love')]});T(/open well/.test(t[0])&&!t[1]&&/heavy lid/.test(t[2])&&t[3]===3&&t[4],'well '+t.slice(1));
/* the shawl leaves the bag */
T(await ev(()=>{W.gear.push("Signy's grey shawl");go('ho_oddveig');gains(R('ho_oddveig','door',1).effects);return !W.gear.includes("Signy's grey shawl")}),'shawl');
/* endings that change */
t=await ev(()=>{const x=(a,k,c,o)=>outText(R(a,k,c,o));flags.delete('ho_boy_done');const s0=x('ho_stone','moss',2);flags.add('ho_boy_done');const s1=x('ho_stone','moss',2);W.facts=[];const l0=x('ho_leeks','thing',1,'lose');W.facts=['salt_cut'];const l1=x('ho_leeks','thing',1,'lose');const g0=x('ho_tl_song','soup',0);flags.add('ho_tl_grandson');return[s0,s1,l0,l1,g0,x('ho_tl_song','soup',0)]});
T(/He is thin/.test(t[0])&&/Leif/.test(t[1])&&!/He is thin/.test(t[1]),'stone');T(/below the old landing/.test(t[2])&&/seen the sea wall yourself/.test(t[3]),'leeks');T(/that singer/.test(t[4])&&/your grandfather/.test(t[5]),'grandfather');
/* ages in words */
t=await ev(()=>{const a=ages('"I am seventy-nine," says Oddveig.');W.day+=360*3;const c=ages('"I am seventy-nine," says Oddveig.');W.day+=360*20;const d=ages('He is sixty-eight years old. seventy-nine');return[a,c,d]});T(/seventy-nine/.test(t[0])&&/eighty-two/.test(t[1])&&/ninety-one years/.test(t[2])&&/hundred and two/.test(t[3]=t[2]),'ages '+t);
/* the mound */
T(await ev(()=>R('ho_mound','deal',3).effects.flags.includes('ho_hid_favour')),'memory');
/* report 3: the gift can be refused, and accepted later */
t=await ev(()=>{W.spouse='toste';W.wed=W.day;['ho_married','ho_spouse_toste'].forEach(f=>flags.add(f));flags.delete('ho_true_love');const due0=!!trueLove(),s=HP.scenes.find(s=>s.id==='ho_true_love'),c=s.steps.told.choices,i=c.findIndex(x=>x.win.effects.flags.includes('ho_wind_declined'));scene(s);step('told');const shown=[...document.querySelectorAll('button')].length;gains(c[i].win.effects);
 const no=[flags.has('ho_true_love'),W.spouse,!!trueLove(),loveOn()],b=c[i].win.effects.people;const a0=heroAge();W.day+=360*2;const a1=heroAge();
 const tp=HP.town.talks.toste.topics||[],k=tp.find(x=>x.id==='ts39');const n=(W.log||[]).length;gains(k.effects);const yes=[flags.has('ho_true_love'),flags.has('ho_wind_declined'),loveOn()];const a2=heroAge();W.day+=360*2;
 return{due0,i,no,b,grew:a1-a0,yes,still:heroAge()-a2,log:W.log.length-n,l:W.log.at(-1)}});
T(t.due0&&t.i>=0&&!t.no[0]&&t.no[1]==='toste'&&!t.no[2]&&!t.no[3]&&t.grew===2&&t.yes[0]&&!t.yes[1]&&t.yes[2]&&t.still===0&&t.log===1,'gift '+JSON.stringify(t));
t=await ev(()=>{const g=(id,i)=>HP.scenes.find(s=>s.id===id).steps.a.choices[i].win.effects;const a=g('ho_f2_hk',1),b=g('ho_f2_hk',2);flags.delete('ho_true_love');const h0=go('ho_f1_hum');flags.add('ho_true_love');const h1=go('ho_f1_hum');flags.add('ho_f_quiet');const w1=go('ho_f2_wolf');flags.delete('ho_f_quiet');const w0=go('ho_f2_wolf');const q=HP.scenes.find(s=>s.id==='ho_q_fire').steps.a.choices.map(c=>/Spark/.test(c.win.effects.log));return[a,b,/We get eighty/.test(h0)&&/rather more than that/.test(h1),/opened the chest after all/.test(w1),/opened the chest after all/.test(w0),q]});
T(!t[0].silver&&!t[0].gear_add&&!t[1].silver&&t[1].gear_add,'bell');T(t[2],'eighty summers');T(t[3]&&!t[4],'wolfskin');T(t[5]+''==='true,false,false','spark '+t[5]);
/* report 4: nobody says the same thing twice, children are always out of the house, greetings fit the place */
t=await ev(()=>{const N=HP.town.nights,out=[];for(const id in N){const a=N[id].asks.map(x=>x.ask);if(new Set(a).size!==a.length)out.push('twice '+id);if(HP.town.talks[id]&&N[id].bond===18&&!N[id].asks.some(x=>x.lvl==='love'))out.push('no love '+id)}
 const mine=Object.entries(N).filter(([,n])=>n.bond===18).map(([,n])=>n.asks.find(x=>x.lvl==='love').ask);if(new Set(mine).size!==mine.length)out.push('shared love');
 /* every invitation at home, with Leif in the house: he must be gone */
 flags.add('ho_leif_home');W.spouse=null;flags.delete('ho_married');flags.delete('ho_with_rurik');const tk0=taken();if(tk0)flags.add('ho_open_'+tk0);W.cheats=W.cheats||{};let n=0,seen=0;const keepN=HP.town.nights;for(const id in keepN)for(const lv of['casual','love'])for(let k=0;k<4;k++){HP.town.nights={[id]:{...keepN[id],needs:{},bond:-99}};W.ask={};flags.add('ho_flirt_'+id);W.bond[id]=lv==='love'?90:20;heart=person(id).gender==='woman'?'Women':'Men';let s=null;for(let i=0;i<40&&!s;i++)s=asks();if(!s)continue;seen++;const x=s.steps.a.text;if(id==='alva'&&lv==='casual')continue;if(!/whole household|everybody young|for the night, and it is quiet/.test(x)){n++;if(n<4)out.push('child '+id+' '+x.slice(0,120))}}
 HP.town.nights=keepN;flags.delete('ho_leif_home');return{out,seen,n}});
T(!t.out.length&&t.seen>150,'nights '+JSON.stringify(t));
t=await ev(()=>{const G=(id,at)=>HP.town.talks[id].greet.filter(g=>ok(g.needs,at)).map(g=>g.text).join('|'),r=[];flags.delete('ho_q_dream_done');r.push(/Nobody may enter/.test(G('eilif','mound')));flags.add('ho_q_dream_done');r.push(!/Nobody may enter/.test(G('eilif','mound'))&&/whenever I like/.test(G('eilif','mound')));r.push(!/full of people/.test(G('sindri','grove'))&&/full of people/.test(G('sindri','hall')));
 r.push(topics('eilif','mound').some(x=>x.id==='eilif3')&&!topics('eilif','mound').some(x=>x.id==='eilif2'));W.heard=W.heard.filter(x=>x!=='kolbein1');const q=()=>topics('kolbein','harbour').some(x=>x.id==='q_eye');const a=q();W.heard.push('kolbein1');r.push(!a&&q());
 const f=HP.scenes.find(s=>s.id==='ho_q_fire').steps.a.choices;flags.delete('ho_fire_home');gains(f[1].win.effects);r.push(!/snoring/.test(G('brenna','forest')));flags.delete('ho_fire_home');r.push(/snoring/.test(G('brenna','forest')));return r});
T(t.every(Boolean),'greetings '+t);
/* report 5: Eilif cannot leave his post before somebody relieves him, Rannulf has a home after his mother */
t=await ev(()=>{const r=[];W.spouse=null;heart='Anyone';H.f='wa';W.part=2;const W0=()=>woo('eilif').find(x=>/spend the night/.test(x.t));W.bond.eilif=40;['ho_flirt_eilif','ho_flirt_rannulf'].forEach(f=>flags.add(f));W.cheats={};flags.delete('ho_q_dream_done');r.push(/leave his post/.test(W0().off));flags.add('ho_q_dream_done');r.push(!W0().off);
 W.bond.rannulf=40;flags.delete('ho_night_rannulf');flags.delete('ho_q_mother_done');const q=()=>woo('rannulf').find(x=>/spend the night/.test(x.t)).win.text;r.push(/nice cave/.test(q()));flags.add('ho_q_mother_done');r.push(/three walls/.test(q()));return r});
T(t.every(Boolean),'eilif '+t);
/* report 6: Toste keeps away from the farm until the hero opens the gate again */
t=await ev(()=>{const r=[],q=x=>document.querySelector(x),A=P.find(x=>x.pack==='tosteadmired').scenes,sc=i=>A.find(s=>s.id===i),e=(i,k,n,w='win')=>addMore(sc(i)).steps[k].choices[n][w].effects,X=(i,k,rx)=>addMore(sc(i)).steps[k].choices.find(c=>rx.test(c.t)).win;
 ADM=1;W.adm=1;W.spouse=null;path='Love';heart='';W.cheats={};['ta_end','ta_goodbye','ta_spring','ta_hay_done','ta_courting','ho_engaged','ho_married'].forEach(f=>flags.delete(f));['ho_start_done','ta_first_bench_done','ta_ash_tree_done','ta_sun_done','ta_bark_read','ta_embers_done','ta_pit_done','ta_ladle_done'].forEach(f=>flags.add(f));W.day=40;W.tday=0;W.part=0;W.bond.toste=60;
 r.push(e('ta_cap','road',1).flags.includes('ta_keep_away'),!X('ta_cap','road',/cap back on/).effects.flags.includes('ta_keep_away'));
 flags.add('ta_cap_done');flags.add('ta_keep_away');let g=guest();r.push(g.s.id==='ta_ask'&&g.at==='well');r.push(!friends().includes('toste'));W.part=2;r.push(!present('home').F.includes('toste'));W.part=0;
 r.push(topics('toste','well').some(x=>x.id==='ts40'));gains(e('ta_ask','well',1));r.push(!flags.has('ta_keep_away'));g=guest();r.push(g.s.id==='ta_hay'&&g.at==='home');r.push(friends().includes('toste'));
 flags.add('ta_keep_away');gains(e('ta_ask','road',1));r.push(flags.has('ta_courting')&&flags.has('ta_slow')&&!flags.has('ta_keep_away'));flags.add('ta_verse_done');flags.delete('ta_hay_done');flags.delete('ta_verse_done');
 /* own effects of extra choices */
 r.push(!X('ta_first_bench','chest',/pepper/).effects.flags.includes('ta_temple')&&X('ta_first_bench','chest',/pepper/).effects.flags.includes('ta_m_pepper'));r.push(!X('ta_ladle','meeting',/whole village/).effects.flags.includes('ta_reader'));r.push(X('ta_ladle','cut',/anything/).effects.flags.includes('ta_m_rake'));
 r.push(X('ta_ash_tree','duck',/politely/).effects.gear_add.includes('Alder duck whistle'));
 r.push(Object.values(sc('ta_sun').steps).flatMap(s=>s.choices).flatMap(c=>[c.win,c.lose]).filter(x=>x&&(x.effects.flags||[]).includes('ta_sun_done')).every(x=>x.effects.gear_add.includes('Dark horn comb')));
 const w=sc('ta_ladle').steps.pea.choices[1].win;flags.delete('ho_drifa_free');r.push(/good deal nearer/.test(outText(w)));flags.add('ho_drifa_free');r.push(!/good deal nearer/.test(outText(w))&&/drum that nobody/.test(outText(w)));flags.delete('ho_drifa_free');
 const D=()=>topics('drifa','hall').map(x=>x.id);H.silver=9;W.heard=W.heard.filter(x=>!/^dr/.test(x));flags.delete('ta_drifa_saddle');flags.delete('ho_drifa_silver');r.push(D().includes('dr1')&&!D().includes('dr6'));flags.add('ta_drifa_saddle');r.push(!D().includes('dr1')&&D().includes('dr6')&&!D().includes('dr8'));W.heard.push('dr6');r.push(D().includes('dr8')&&!D().includes('dr2'));flags.add('ho_drifa_silver');r.push(D().includes('dr7')&&!D().includes('dr8'));return r.map((x,i)=>x?'':i).filter(x=>x!=='')});
T(!t.length,'report 6: '+t);
await p.screenshot({path:`/tmp/cg_${w}.png`});console.log(w,'bad',JSON.stringify(bad))}));await b.close()})();
