/* report 11 (the engine): love that has ended, lost answers, saving in the middle of things, days of children, ages. node engine.js [folder] */
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),D0=process.argv[2]||'/mnt/project-files/dnd-spill/design/scenes/tester';await Promise.all([[390,844],[840,900]].map(async([w,h])=>{const p=await b.newPage({viewport:{width:w,height:h}});const er=[];p.on('pageerror',e=>er.push(String(e.stack||e).slice(0,300)));await p.addInitScript(()=>{/* time goes by until something important happens, and all the way to the end */window.E1=n=>{let s=pass(n),i=0;while(s.id==='timecard'&&i++<300){const c=s.steps.a.choices[0];if(c.t==='Stay here today')return s;const e=c.go();if(!/^mw_|^ho_/.test(e.id))return{nx:e};s=goOn()}return s};window.ALL=n=>{let s=pass(n);while(s.id==='timecard')s=goOn();return s}});await p.goto('file://'+D0+'/index.html');await p.waitForTimeout(400);
console.log(w,await p.evaluate(async()=>{const q=x=>document.querySelector(x),bad=[],T=(o,t)=>{if(!o)bad.push(t)},rnd=Math.random;
const start=(f='wa',day=100)=>{H.folk='Mortal human';H.f=f;H.age=24;suggest();heart='';home();ADM=0;for(const k in AUTO)delete AUTO[k];localStorage.removeItem('wt.world');delete AUTO['wt.world'];openTown(HP);q('#nw').click();flags.clear();flags.add('ho_start_done');S=null;W.day=day;W.food=9;H.silver=50;place('home')};
const next=()=>{for(let g=0;g<80&&q('#n');g++)q('#n').click()},pickC=i=>{next();q(`#ch [data-i="${i}"]`).click()},reload=()=>{const o=JSON.parse(JSON.stringify(autoGet()));play(o)},fakeKid=(age,o={})=>{W.kids=[{name:'Asta',gender:'girl',by:null,day:W.day-Math.round(age*360),...o}];kidInit(W.kids[0]);[1,4,8,12,16,18].forEach(m=>{if(m<Math.floor(age))W.kids[0].m[m]=1})};
/* 1, 19: Toste as a friend, undecided, or gone */
for(const f of['ta_m_friendnow','ta_undecided','ta_goodbye','ta_spring']){start();['ho_lover_toste','ho_night_toste','ta_end','ta_cap_done',f].forEach(x=>flags.add(x));W.bond.toste=70;T(other()!=='toste'&&!loved('toste'),'still a lover '+f);cleanPreg();T(!flags.has('ho_lover_toste')&&flags.has('ho_night_toste'),'memory '+f);T(friends().includes('toste')===!/goodbye|spring/.test(f),'camp '+f)}
start();['ho_night_toste','ta_end','ta_lovers'].forEach(x=>flags.add(x));T(other()==='toste'&&loved('toste'),'sweethearts again');start();flags.add('ta_cap_done');W.bond.toste=50;W.comp={id:'toste',d:W.day};T(comp()==='toste','comp');flags.add('ta_keep_away');T(!comp()&&!askAlong('toste').length,'keep away comp');
/* 2, 3: the answer is shown before the next part */
start();S={...HP.scenes.find(s=>s.id==='ho_start')||HP.scenes[0]};hist=[];
{const s=P.flatMap(p=>p.scenes).find(s=>s.id==='ta_good_door');scene(s);const k=Object.keys(s.steps).find(k=>s.steps[k].parts);step(k,say('This answer must be seen.',{}));T(hist.some(x=>/must be seen/.test(x.t)),'lost answer')}
/* 4, 5: a no changes nothing */
for(const id of Object.keys(CR)){const x=(likesMe(id)?'':'n');if(!x)continue;W.bond[id]=20;for(const c of woo(id))if(/^Flirt/.test(c.t))T(!(c.win.effects.people||[]).length,'bond for a no '+id)}
start('ma');T(!wedWords('alva')[0].win.effects.people,'alva no');start();T(!wedWords('rurik')[1].win.effects.people,'wait no');
/* 6, 7: children are away */
start('ma');fakeKid(5);W.part=2;for(const id of Object.keys(CR)){if(!grown(person(id))||!likesMe(id))continue;W.bond[id]=60;flags.add('ho_flirt_'+id);const c=woo(id).find(c=>/spend the night/.test(c.t));if(c)T(/whole household/.test(c.win.text)&&!(id==='oddveig'&&/Oddveig's for/.test(c.win.text)),'children '+id)}T(/whole household/.test(homeAlone('oddveig')),'oddveig');
/* 8: the kiss that waits */
start();W.spouse='toste';W.wed=100;W.bond.toste=80;['ho_spouse_toste','ta_kiss_waits','ta_first_kiss','ho_true_love'].forEach(f=>flags.add(f));T(HP.town.talks.toste.topics.some(t=>t.id==='ts41'&&ok(t.needs,'home')),'ts41 hidden');T(hope()==='wait','hope '+hope());for(let i=0;i<60;i++){W.ask={};const a=asks();if(a&&a.id==='ask_toste'){T(0,'spouse asks');break}}
/* 9 */
home();H.f='wa';H.age=20;list(P.find(p=>p.pack==='manylovers'));T(!q('[data-s=the_dry_bowl]')&&/Told by a father/.test(m.innerText),'father');q('[data-s=half_a_keel]').click();T(/46 years old/.test(hist[0].t),'age line '+hist[0].t);const fl=flags.size;next();q('#ch [data-i="0"]').click();next();if(!q('#a')){T(/Undo/.test(q('#b').textContent),'undo label');q('#b').click();T(flags.size===fl,'loose undo')}
/* 10: the newest save */
start();W.day=12;saveW();const so=Storage.prototype.setItem;Storage.prototype.setItem=()=>{throw new Error('full')};W.day=13;await new Promise(r=>setTimeout(r,5));saveW();T(autoGet().W.day===13,'old save won');Storage.prototype.setItem=so;saveW();
/* 12: closed on the last page */
start();const sc=HP.scenes.find(s=>s.id==='ho_ylva1');scene(sc);for(let g=0;g<30&&!q('#x');g++){next();if(q('#x'))break;q('#ch [data-i]').click()}T(autoGet().W.did.ho_ylva1===100,'no date');reload();T(W.did.ho_ylva1===100,'no date after load');
start();['ta_end','ta_spring','ta_good_door_done'].forEach(f=>flags.add(f));saveW();reload();T(W.did.ta_good_door===100,'date mended');W.day=100+5*360+1;W.season='spring';T(!block(HP.scenes.find(s=>s.id==='ho_e_cuckoo')).startsWith('no'),'cuckoo too old');T(/cuckoo/.test(goal()),'goal');
/* 13, 22, 24: big days wait for an answer, also one day at a time */
start();fakeKid(0.99);W.kids[0].day=W.day-355;let s=E1(30);T(s.nx&&s.nx.id==='moment_1','moment '+(s.nx&&s.nx.id));T(!W.kids[0].m[1],'marked too early');reload();T(S&&S.id==='timecard'&&S.steps.a.choices[0].t==='The First Word','moment lost');while(q('#n'))q('#n').click();q('[data-i]').click();T(S.id==='moment_1','moment not shown');T(q('#b').style.display==='none','leave shown');pickC(0);next();T(W.kids[0].m[1]===1,'not marked');q('#x').click();T(!kidEvent()&&!W.ev,'again');
start();fakeKid(4);W.kids[0].day=W.day-4*360+1;W.sleep=1;back();T(S&&S.id==='moment_4','not on a long rest');
/* 14: news */
start();W.preg=[{by:'rurik',w:'hero',day:W.day-155,know:20,told:0,s:{dad:1,blood:1,m2:1}}];W.sleep=1;back();T(S&&S.id==='tell_rurik','late '+(S&&S.id));reload();T(S&&S.id==='tell_rurik'&&W.preg[0].told,'news lost');pickC(0);next();q('#x').click();T(autoGet().W.preg[0].told>0&&!autoGet().W.ev,'told not kept');
start();W.preg=[{by:'rurik',w:'hero',day:W.day-70,know:90,told:0,s:{}}];saveW();scene(tellHim(W.preg[0]),snap());reload();T(!W.preg[0].told,'told without an answer');
/* 15, 16: leave in the middle */
start();const hc=HP.scenes.find(s=>s.id==='ho_child');W.spouse='rurik';W.wed=1;W.preg=[{by:'rurik',w:'hero',day:W.day-275,know:1,told:1,s:{}}];const xp0=W.xp||0;scene(hc);for(let g=0;g<20&&!W.child&&!q('#x');g++)pickC(0);T(W.child,'no child');next();if(!q('#x')){q('#b').click();T(!W.child&&W.preg.length===1&&(W.xp||0)===xp0,'half a birth')}
/* 17 */
start('wa',1);W.spouse='toste';W.wed=1;flags.add('ho_wind_declined');W.day=1+5*360;const a0=heroAge();S={cast:[]};gains({flags:['ho_true_love'],drop:['ho_wind_declined']});W.day+=720;T(a0===29&&heroAge()===29,'age '+a0+' '+heroAge());
/* 18 */
start();flags.add('ho_with_rurik');flags.add('ho_engaged');T(other()==='rurik'&&hope()==='wait','engaged takes for granted');Math.random=()=>0;W.preg=[];for(let i=0;i<5;i++)dayOn({});Math.random=rnd;T(!pregs().length,'child while waiting');flags.add('ho_night_rurik');T(hope()==='fate','fate');
/* 21 */
start('wa',2);const Q0=HP.town.quests.find(q=>q.hold&&q.hold.strict);if(Q0){flags.add(Q0.start);W.qday={[Q0.start]:W.day};T(whyNot(13),'full moon past the limit');const r=E1(60);T(!flags.has(Q0.start)&&r,'limit crossed in time')}else bad.push('no strict quest');
/* 23 */
start();W.preg=[{by:'rurik',w:'hero',day:W.day-119,know:0,told:0,s:{blood:1,m2:1,m3:1}}];s=E1(20);T(s.nx&&s.nx.id==='kick_self','kick '+(s.nx&&s.nx.id));
/* 25 */
start();T(!/data-do="over"/.test(card_({id:'x',slot:'wt.admired',label:'a',at:1,o:autoGet()},1)),'save over other story');
/* 27, 28 */
W.bond.ylva=99;bondUp('ylva',9);T(W.bond.ylva===100,'over 100');flags.add('zz');T(!fits({folk:['Mortal human'],not_flags:['zz']})&&fits({not_flags:['yy']})&&!fits({not_flags:['zz']})&&!fits({class:['x']}),'fits');
/* 29 */
for(const x of [...PT.folk]){start();H.folk=x.f[0];const s=HP.scenes.find(s=>s.id===x.s)||P.flatMap(p=>p.scenes).find(s=>s.id===x.s);if(!s)continue;const y=together(addMore(s)),c=y.steps[x.k].choices.find(c=>c.t===x.t);T(c&&JSON.stringify(c.win.effects)===JSON.stringify(s.steps[x.k].choices[x.as_].win.effects),'borrowed '+x.s)}
/* 30 */
start();W.spouse='toste';W.wed=1;W.day=26*360;flags.add('ho_true_love');flags.add('ho_au1');W.arc={[ARC.findIndex(a=>a[4].includes('ho_au3'))]:3*360};T(!!grower()&&grower().id==='thorir','thorir');{const g=trueLove();T(/son of Alva and Ubbe/.test(g.steps.a.text),'grand text')}W.day=22*360;T(!grower(),'too young');
/* 31 */
start();H.name='Bjorn the Red';for(let i=0;i<8;i++){W.kids=(W.kids||[]).concat({name:NG[i],gender:'girl',day:1,by:'rurik',t:{},m:{1:1},h:50})}W.preg=[{by:'rurik',w:'hero',day:W.day-275,know:1,told:1,s:{belly:1,kick:1}}];const bi=news0(),nm=(bi.steps.name||bi.steps.a).choices.map(c=>c.win.effects.child.name);T(nm.length===3&&!nm.some(n=>/\d|Bjorn/.test(n)||used().has(n)),'names '+nm);
/* 32, 33 */
start();flags.add('ho_boy');flags.add('ho_leif_home');saveW();W.day+=720;T(yrs('leif')===2,'leif '+yrs('leif'));T(ageWord(112)==='a hundred and twelve'&&ageWord(79)==='seventy-nine'&&ageWord(100)==='a hundred','words '+ageWord(112));
/* 35 */
fakeKid(2.2);T(kidDay(W.kids[0]).steps.a.choices.some(c=>/spoon/.test(c.t))&&!kidDay(W.kids[0]).steps.a.choices.some(c=>/dangerous/.test(c.t)),'toddler');
/* 36 */
start();fakeKid(12.1);s=kidEvent();T(s&&s.id==='moment_12','12');scene(s);pickC(0);next();q('#x').click();T(gone(W.kids[0]),'not away');place('home','talk');T(/farm in the south/.test(m.innerText),'not said');s=E1(400);T(s.nx&&s.nx.id==='home_again','home again '+(s.nx&&s.nx.id));scene(s.nx);pickC(0);next();T(!gone(W.kids[0]),'still away');
/* 39, 40 */
hero();q('#h').value='Women';q('#h').onchange({target:q('#h')});T(JSON.parse(localStorage.getItem('wt.hero')).heart==='Women','heart');start();S={cast:[]};gains({renown:2,moral:{honor:1}});S=null;place('home');panel('Hero');T(/Fame 2/.test(q('#panel').innerText)&&/Honor \+1/.test(q('#panel').innerText),'fame');panel('');
for(const L of Object.values(PART_))for(const t of L)T(!/bishop/.test(t),'bishop');
if(document.documentElement.scrollWidth>innerWidth)bad.push('wide');return JSON.stringify({bad})}),'errors',JSON.stringify(er))}));await b.close()})().catch(e=>{console.log('CRASH',e.message.slice(0,900));process.exit(1)});
