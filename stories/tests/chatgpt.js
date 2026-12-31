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
T(!t[0].silver&&!t[0].gear_add&&!t[1].silver&&t[1].gear_add,'bell');T(t[2],'eighty summers');T(t[3]&&!t[4],'wolfskin');T(/^true(,false){2,}$/.test(t[5]+''),'spark '+t[5]);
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
t=await ev(()=>{const r=[],F=f=>flags.add(f),X=f=>flags.delete(f),sc=i=>addMore(P.flatMap(p=>p.scenes).concat(HP.scenes).find(s=>s.id===i)),ch=(i,k,t)=>sc(i).steps[k].choices.find(c=>c.t.startsWith(t)),fx=(i,k,t,w='win')=>ch(i,k,t)[w].effects,all_=/undefined/;
 const keep=[...flags],bond={...W.bond},sp=W.spouse;W.spouse='';['ta_goodbye','ta_spring','ta_m_friendnow','ta_undecided','ho_married','ho_spouse_toste','ta_wed','ta_wedding','ta_engaged','ho_engaged'].forEach(X);
 /* 0: still asked to keep away: the farm step is the beach, and only the invitation opens the gate */
 F('ta_keep_away');S=sc('ta_two_packs');hist=[];step('farm');r.push(/on an upturned boat/.test(all())&&S.steps.farm.alt[0].choices.map(c=>!!(c.win.effects.drop||[]).length).join()==='true,false,false');X('ta_keep_away');hist=[];step('farm');r.push(/opens the barn door/.test(all()));
 r.push(/make love/.test(ch('ho_e_goats','a','Climb up').t)&&/make love/.test(ch('ta_verse','fire','Say that you love him too').t)&&/kiss him/.test(ch('ho_e_cuckoo','a','Say yes to a walk').t));
 r.push(['Ask him to stay','Ask to meet','Say a kind'].every(t=>(fx('ta_good_door','outside',t).drop||[]).includes('ta_engaged')));
 r.push(!fx('ta_verse','fire','Ask for a little time').people&&!fx('ta_verse','lamp','Say no to the kiss').people&&!fx('ho_e_cuckoo','a','Say goodbye').people);
 /* 5: friends or undecided: nothing romantic */
 const TT=()=>topics('toste','hall').map(x=>x.id);W.heard=W.heard.filter(x=>!/^ts/.test(x));F('ta_first_kiss');F('ta_end');F('ta_ash_tree_done');W.bond.toste=60;const a0=TT();F('ta_undecided');const a1=TT();X('ta_undecided');F('ta_m_friendnow');const a2=TT();X('ta_m_friendnow');
 r.push(a0.includes('ts11')&&!a1.includes('ts11')&&!a2.includes('ts11')&&!a2.includes('ts12')&&!a2.includes('ts10'));r.push(!a0.includes('ts42')&&['ts42','ts43','ts44'].every(x=>a1.includes(x))&&!a2.includes('ts43'));
 const N=HP.town.nights.toste.needs;F('ta_undecided');r.push(!ok(N));X('ta_undecided');r.push(ok({...N,path:undefined}));
 r.push(fx('ho_e_cuckoo','a','Answer him').flags.includes('ta_undecided')&&fx('ho_e_cuckoo','a','Ask him what he has').flags.includes('ta_undecided'));
 r.push(!fx('ta_good_door','ring','Lean your forehead').flags.includes('ta_first_kiss'));X('ta_first_kiss');F('ta_kiss_waits');W.spouse='toste';r.push(TT().includes('ts41'));F('ta_first_kiss');r.push(TT().includes('ts41'));X('ta_kiss_waits');r.push(!TT().includes('ts41'));W.spouse='';
 /* 12: the flower only when you kept one; the crack only when there is one */
 const o=ch('ho_e_horse','a','Go up to him').win;X('ta_m_woolflowers');r.push(!/belt/.test(outText(o)));F('ta_m_woolflowers');r.push(/belt/.test(outText(o)));const b=ch('ho_e_race','a',"Ask Toste").win;X('ta_m_boatcrack');r.push(!/dark line/.test(outText(b)));F('ta_m_boatcrack');r.push(/dark line/.test(outText(b)));
 delete W.did.ta_goodbye;F('ta_engaged');F('ta_goodbye');tidyToste();r.push(!flags.has('ta_engaged')&&W.did.ta_goodbye===W.day);
 r.push(!/Leif/.test(JSON.stringify([sc('ho_e_peas'),sc('ho_e_race')])));r.push(fx('ta_cap','road','Ask him to come in').flags.includes('ta_logs'));
 flags.clear();keep.forEach(F);W.bond=bond;W.spouse=sp;delete W.did.ta_goodbye;S=null;return r.map((x,i)=>x?'':i).filter(x=>x!=='')});
T(!t.length,'report 7: '+t);
t=await ev(()=>{const r=[],F=f=>flags.add(f),X=f=>flags.delete(f),sc=i=>P.flatMap(p=>p.scenes).find(s=>s.id===i),st=(i,k)=>sc(i).steps[k],ch=(i,k,t)=>st(i,k).choices.find(c=>c.t.startsWith(t)),keep=[...flags],all_=(i,k,...f)=>{f.forEach(F);const x=st(i,k),o=withExtra({...x,...((x.alt||[]).find(holds)||{})});f.forEach(X);return o};flags.clear();
 r.push(!ch('th_love','light','Say no to a kiss').win.effects.people&&!ch('th_love','walk','Take his offered').win.effects.romance);
 r.push(/red cowhide/.test(all_('th_willow','reed','th_ferry_debt'))&&!/cowhide/.test(all_('th_willow','reed','th_ferry_debt','th_steinvor_free'))&&!/cowhide/.test(all_('th_willow','reed')));
 r.push(/cannot tell if this is it/.test(all_('th_lamps','bank','th_lost_voice'))&&/grandmother's voice/.test(all_('th_lamps','bank')));
 const w=ch('th_lamps','bank','Pick out').win;r.push(/catch in the high/.test(outText(w)));F('th_lost_voice');r.push(!/catch in the high/.test(outText(w))&&/stopped for breath/.test(outText(w)));X('th_lost_voice');
 r.push(/^A root lifts/.test(all_('th_price','wit'))&&!/A root lifts/.test(all_('th_price','wit','th_roots')));
 r.push(/sick man that your song/.test(all_('th_stitch','truth'))&&!/sick man that your song/.test(all_('th_stitch','truth','th_bard_told'))&&!/small charm/.test(all_('th_stitch','truth','th_charm')));
 r.push(/^Out in the court/.test(all_('th_tongue','court','th_from_screen'))&&!/Out in the court/.test(all_('th_tongue','court')));
 const v=ch('th_willow','song','Sing the verse').req;F('th_ladle_done');r.push(!fits(v));F('th_bard_verse');r.push(fits(v));
 const d=ch('tb_nine_days','sunset','Press the loose').req;r.push(!fits(d));F('tb_chest_secret');r.push(fits(d));F('tb_ring_safe');r.push(!fits(d));
 const k=ch('tb_nine_days','sunset','Ask Runolf').win;r.push(/"Cut him open," says/.test(outText(k)));F('tb_knows_jarl');r.push(!/"Cut him open," says/.test(outText(k))&&/orders him to cut/.test(outText(k)));
 r.push(/old law/.test(all_('tb_nine_days','square','tb_guest_law'))&&/old law/.test(all_('tb_empty_grave','escape','tb_guest_law'))&&!/old law/.test(all_('tb_nine_days','square')));
 flags.clear();keep.forEach(F);return r.map((x,i)=>x?'':i).filter(x=>x!=='')});
T(!t.length,'report 8: '+t);
t=await ev(()=>{const r=[],F=f=>flags.add(f),X=f=>flags.delete(f),sc=i=>P.flatMap(p=>p.scenes).find(s=>s.id===i),ch=(i,k,t)=>sc(i).steps[k].choices.find(c=>c.t.startsWith(t)),keep=[...flags];flags.clear();
 r.push(!ch('fm_birk','thread','Tie a friendship').lose.effects.people);
 const who={};for(const p of P)for(const s of p.scenes)for(const c of s.cast||[])if(c.name&&!/^Your /.test(c.name))(who[c.id]=who[c.id]||new Set()).add(c.name.split(' ')[0]+(c.age||''));const twice=Object.keys(who).filter(i=>who[i].size>1&&'vigdis runa styr aslak frida una svala aud dagny ragna'.split(' ').includes(i));r.push(!twice.length);
 r.push(['the_weight_of_land','goose_in_court','bread_by_the_ell','night_shift','a_cut_of_the_road','sleeping_dogs','the_first_wake','the_quiet_end','the_hole_in_the_door'].every(i=>!/\b(Vigdis|Runa|Styr|Aslak|Frida|Una|Svala|Aud|Dagny|Ragna)\b/i.test(JSON.stringify(sc(i)).replace(/ragna_\w+/g,''))));
 for(const s of P.filter(p=>p.pack==='firstmeetings').flatMap(p=>p.scenes))for(const [k,x] of Object.entries(s.steps))for(const c of x.choices){const e=(c.win||{}).effects||{};if((e.flags||[]).some(f=>/_lovers$/.test(f)))r.push(/lover|your loves/.test(c.t))}
 const g=ch('six_red_beads','girl','Smash').win;r.push(/nothing left to sell/.test(outText(g)));F('six_bought');r.push(/you paid for/.test(outText(g))&&/cake you bought/.test(outText(ch('six_red_beads','girl','Find out').win)));X('six_bought');
 const pr=sc('goose_in_court').steps.price;r.push(!/A handful/.test(withExtra(pr)));F('gc_little');r.push(/A handful/.test(withExtra(pr)));
 flags.clear();keep.forEach(F);return r.map((x,i)=>x?'':i).filter(x=>x!=='')});
T(!t.length,'report 9: '+t);
t=await ev(()=>{const r=[],F=f=>flags.add(f),X=f=>flags.delete(f),L=P.filter(p=>['love','manylovers','firstmeetings'].includes(p.pack)).flatMap(p=>p.scenes),sc=i=>L.find(s=>s.id===i),ch=(i,k,t)=>{const c=sc(i).steps[k].choices.find(c=>c.t.startsWith(t));if(!c)r.push('missing '+t);return c||{win:{effects:{}}}},keep=[...flags];flags.clear();
 for(const s of L)for(const [k,x] of Object.entries(s.steps))for(const c of x.choices)for(const w of['win','lose']){const o=c[w];if(!o)continue;const e=o.effects||{},at=s.id+'.'+k+': '+c.t;if(o.next&&!s.steps[o.next])r.push('no step '+at);
  if(e.intimacy&&!/^Say yes to a night together/.test(c.t))r.push('night '+at);
  if((e.flags||[]).some(f=>/_(refused|ended|declined|wedding_no|not_tonight)$/.test(f))&&s.id!=='the_whole_morning'&&!c.bad&&(e.people||[]).length)r.push('no costs '+at);
  if(/^Say (no|you only)|^Decline|^Change your|^Say you have changed/.test(c.t)&&(e.people||[]).length)r.push('no costs '+at)}
 for(const s of L)if(Object.values(s.steps).some(x=>x.choices.some(c=>(c.win.effects||{}).intimacy))&&!Object.values(s.steps).every(x=>!x.choices.some(c=>(c.win.effects||{}).intimacy)||x.choices.some(c=>!(c.win.effects||{}).intimacy)))r.push('no way out '+s.id);
 const q=P.flatMap(p=>p.scenes).flatMap(s=>s.cast||[]).filter(c=>c.id==='ask');if(q.some(c=>c.age===44))r.push('ask twice');
 const kin=sc('the_red_shields').steps.kin;if(!/wedding party/.test(withExtra(kin)))r.push('kin');F('vig_told');if(/wedding party/.test(withExtra(kin)))r.push('kin2');
 const f=ch('the_whole_morning','free','Ask to give').req;if(fits(f))r.push('free');F('birk_no_answer');if(!fits(f))r.push('free2');
 const a=ch('six_at_the_table','stool','Say yes, and ask').req,b=ch('six_at_the_table','stool','Say yes, and let').req;F('ask_put_off');if(fits(a)||!fits(b))r.push('six');F('keys_at_the_belt_done');if(!fits(a)||fits(b))r.push('six2');
 flags.clear();['ask_married','eld_lovers'].forEach(F);S=sc('the_whole_morning');gains(ch('the_whole_morning','word','Choose {birk').win.effects);if(flags.has('ask_married')||flags.has('eld_lovers')||!flags.has('birk_only'))r.push('drop');S=null;
 flags.clear();keep.forEach(F);return r});
T(!t.length,'report 10: '+t.join(' / '));
await p.screenshot({path:`/tmp/cg_${w}.png`});console.log(w,'bad',JSON.stringify(bad))}));await b.close()})();
