/* people with lives of their own: rules, and how the hero gets to know. node lives.js [folder] */
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),D0=process.argv[2]||'/mnt/project-files/dnd-spill/design/scenes/tester';await Promise.all([[390,844],[840,900]].map(async([w,h])=>{const p=await b.newPage({viewport:{width:w,height:h}});const er=[];p.on('pageerror',e=>er.push(String(e.stack||e).slice(0,300)));await p.addInitScript(()=>{/* time goes by until something important happens, and all the way to the end */window.E1=n=>{let s=pass(n),i=0;while(s.id==='timecard'&&i++<300){const c=s.steps.a.choices[0];if(c.t==='Stay here today')return s;const e=c.go();if(!/^mw_|^ho_/.test(e.id))return{nx:e};s=goOn()}return s};window.ALL=n=>{let s=pass(n);while(s.id==='timecard')s=goOn();return s}});await p.goto('file://'+D0+'/index.html');await p.waitForTimeout(400);
console.log(w,JSON.stringify(await p.evaluate(async()=>{const q=x=>document.querySelector(x),bad=[],T=(o,t)=>{if(!o&&bad.length<25)bad.push(t)},all=Object.keys(HP.town.talks);
const start=(f='wa',day=100,folk='Mortal human')=>{H.folk=folk;H.f=f;H.age=24;suggest();heart='';home();ADM=0;for(const k in AUTO)delete AUTO[k];localStorage.removeItem('wt.world');delete AUTO['wt.world'];openTown(HP);q('#nw').click();flags.clear();flags.add('ho_start_done');S=null;W.day=day;W.food=9;H.silver=50;delete W.lives;place('home')};
const next=()=>{for(let g=0;g<80&&q('#n');g++)q('#n').click()},tag=/\{|undefined|NaN|null/;const st={};
/* years go by: the rules hold every day */
for(let r=0;r<4;r++){start(r%2?'ma':'wa',1);for(const id of all)if(r>1)W.bond[id]=20;if(r===3){flags.add('ho_barrel_done');flags.add('ho_with_rurik');}
 let cnt={p:0};for(let i=0;i<360*(r===2?12:3);i++){const p0=lives().p.length;W.day++;liveDay();const L=lives();cnt.p+=Math.max(0,L.p.length-p0);
  const ids=L.c.flatMap(c=>[c.a,c.b]);T(new Set(ids).size===ids.length,'two pairs');for(const c of L.c){T(suits(c.a,c.b),'suits '+c.a+c.b);T(![c.a,c.b].some(x=>NEVER.includes(x)||!grown(person(x))),'never '+c.a+c.b);T(!(r===3&&[c.a,c.b].includes('rurik')),'the hero\'s sweetheart');T(c.s<3||![c.a,c.b].includes('alva'),'alva wed');if(r<2)T(![c.a,c.b].some(x=>['ylva','rurik','vigdis','aslak'].includes(x)&&!W.bond[x]),'not met')
   if(W.day<360&&r<3)T(![c.a,c.b].some(x=>STORY.includes(x)),'story too early')}
  for(const x of L.p){T(isW(x.f)&&!isW(x.m),'gender');T(W.day-x.day<=270,'too long');T(person(x.f).age==='ancient'||person(x.f).age<=47,'too old '+x.f)}
  if(i>200)for(const id in L.n)T(L.n[id].length<=4,'pile '+id)}
 st['r'+r]={pairs:lives().c.length,wed:lives().c.filter(c=>c.s>2).length,preg:cnt.p,kids:lives().k.length}
 /* nobody has said a word: nothing may show */
 for(const id of all)T(!lifeTie(id),'leak '+id+lifeTie(id));T(!(W.log||[]).some(l=>/married|have a (son|daughter)/.test(l.t)),'log leak');
 /* then the hero meets everybody, several times */
 for(let k=0;k<5;k++){for(const id of all){W.here='well';talk(id,'well');const t=hist.map(x=>x.t).join(' ');T(!tag.test(t),'words '+t.slice(0,90));for(const c of S.steps.hub.choices)T(!tag.test(tk(c.t)+(c.win?tk(c.win.text):'')),'choice '+c.t);T(S.steps.hub.choices.some(c=>c.bye),'bye');back()}W.day++}
 T(lives().c.filter(c=>c.s>1).some(c=>c.k>1),'never told '+r)}
/* every text, for every person, with a girl and a boy */
for(const id of all.filter(x=>!NEVER.includes(x)))for(const o of['skorri','una'])for(const key of[...Object.keys(LF.T),...Object.keys(LF.B)])for(const g of['girl','boy']){const t=lifeText(id,key,o,{name:'Asta',gender:g,f:id,m:o,day:W.day-720});T(!tag.test(t)&&t.length>60&&((t.match(/"/g)||[]).length%2===0),'text '+key+id+t.slice(0,60))}
/* a pregnancy, step by step */
const preg=(o={})=>{start(o.f||'wa',400,o.folk);const L=lives();L.p=[{f:'una',m:'kolbein',day:400-(o.n||60),near:0,r:50,w:60,kf:0,km:0,hk:0,s:{},...o.x}];W.bond.una=o.b||5;W.bond.kolbein=5;return L.p[0]};
let x=preg();let t=lifeTalk('una');T(!x.hk&&t&&t.L[0].roll&&!t.o,'sign');T(!lifeTie('una')&&!lifeHint('una'),'sign leaks');T(!lifeTalk('una'),'sign twice');T(!lifeTalk('kolbein'),'he does not know, and neither do you');lifeDo(t.L[0].win.effects.life);T(x.hk===400&&/expecting/.test(lifeTie('una')),'understood');
W.day++;t=lifeTalk('kolbein');T(t&&t.L.length===2&&!x.km,'blind');lifeDo(t.L[1].win.effects.life);T(x.km,'told him');
x=preg({folk:'Wolf-kin',n:14});t=lifeTalk('una');T(x.hk&&/scent/.test(t.text)&&!/partner/.test(t.text),'wolf nose '+(t&&t.text));x=preg({n:14});T(!lifeTalk('una'),'human too early');
x=preg({x:{kf:380},b:70});t=lifeTalk('una');T(x.hk&&t.o==='kolbein','tells a friend');W.day++;t=lifeTalk('una');T(t&&t.L[0].win.effects.life.k==='km','not told');
x=preg({x:{kf:380,km:390}});W.bond.kolbein=70;t=lifeTalk('kolbein');T(x.hk&&t.o==='una','father tells');T(!lifeTalk('kolbein'),'father twice');
x=preg({n:155});t=lifeTalk('una');T(x.hk&&x.s.belly,'belly');
/* fathers: Rurik sees it, a changeling senses it, the belly tells the rest */
start('wa',100);lives().p=[{f:'una',m:'rurik',day:41,near:0,r:50,w:90,kf:91,km:0,hk:0,s:{}},{f:'jorunn',m:'finn',day:60,near:1,r:50,w:90,kf:0,km:0,hk:0,s:{}},{f:'dis',m:'geir',day:-49,near:0,r:50,w:90,kf:60,km:0,hk:0,s:{}},{f:'aud',m:'geir',day:59,near:0,r:75,w:90,kf:0,km:0,hk:0,s:{}}];const P_=[...lives().p];W.day++;liveDay();T(P_[0].km,'rurik sees');T(P_[1].km,'changeling senses');T(P_[2].km,'late');T(P_[3].kf&&!P_[3].km,'sea-born senses it herself');
/* birth */
x=preg({n:269,x:{kf:300,km:330}});W.day++;liveDay();T(!lives().p.length&&lives().k.length===1,'birth');T(!lifeTie('una'),'birth leaks');t=lifeTalk('una');T(t&&t.text.includes(lives().k[0].name)&&/mother of/.test(lifeTie('una')),'newborn '+(t&&t.text));T(used().has(lives().k[0].name),'name used');W.day+=800;t=lifeTalk('kolbein');T(t&&/two/.test(t.text),'grown '+(t&&t.text));
/* names never run out */
start();for(let i=0;i<60;i++){lives().k.push({name:'x',f:'una',m:'kolbein',day:0});lives().k[i].name=babyNames(i%2)[0]}T(new Set(lives().k.map(k=>k.name)).size===60&&babyNames(1).length>3,'names run out '+babyNames(1).length);
/* a companion tells it in the evening, and leaving does not lose it */
start();W.bond.ylva=50;W.comp={id:'ylva',d:W.day};tellLater('ylva','in_love','sigrun');lives().c.push({a:'ylva',b:'sigrun',s:1,d:W.day});rest('eve');T(S&&S.id==='life_ylva'&&W.part!==2,'companion silent');next();q('#ch [data-i="0"]').click();next();T(q('#x'),'no end');q('#x').click();T(!lives().n.ylva,'told twice');rest('eve');T(W.part===2,'evening');
/* somebody who belongs with another says no, unless the cheat is on */
start('ma');lives().c.push({a:'una',b:'kolbein',s:3,d:1});W.bond.una=40;flags.add('ho_flirt_una');let c=woo('una');T(c.some(y=>/Flirt/.test(y.t)&&/belong with Kolbein/.test(y.win.text))&&!c.some(y=>/night/.test(y.t)),'wed flirts');S={cast:[]};gains(c.find(y=>/Flirt/.test(y.t)).win.effects);S=null;T(/married to Kolbein/.test(lifeTie('una'))&&!woo('una').some(y=>/Flirt|night/.test(y.t)),'again');(W.cheats=W.cheats||{}).charm=1;if(trick('charm')){c=woo('una');T(c.some(y=>/spend the night/.test(y.t)&&!y.off||/^Only in the evening/.test(y.off)),'allure');T(!held('una'),'cheat held')}else bad.push('cheat name');W.cheats={};
/* a love story with somebody who is taken waits */
for(const id of['ylva','rurik','vigdis','aslak']){start(id==='ylva'||id==='vigdis'?'ma':'wa');const N=HP.scenes.filter(s=>courtsOf(s).includes(id));T(N.length,'no court scenes '+id);lives().c.push({a:id,b:'jorunn',s:3,d:1,k:3});T(N.every(s=>/belongs with Jorunn/.test(block(s))),'open '+id)}
/* the hero chooses somebody: that love wins */
start();lives().c.push({a:'rurik',b:'jorunn',s:1,d:90});flags.add('ho_rurik_love');W.day++;liveDay();T(!pairOf('rurik'),'hero first');
/* Alva and Ubbe */
start('wa',1);flags.add('ho_barrel_done');for(let i=0;i<8;i++)ALL(360);T(flags.has('ho_au3')&&lives().c.some(c=>c.arc&&c.s===3)&&lives().k.some(k=>k.name==='Thorir'),'arc');T(!(W.log||[]).some(l=>/Alva and Ubbe/.test(l.t)),'arc told');{const a=lifeTalk('alva');T(a&&(/Thorir|married/.test(a.text)||carries('alva')),'arc text '+(a&&a.text.slice(0,60)))}T(thorir()>0,'thorir');
start('wa',2000);flags.add('ho_au1');flags.add('ho_au2');saveW();play(JSON.parse(JSON.stringify(autoGet())));liveDay();T(/married to Ubbe/.test(lifeTie('alva')),'old save '+lifeTie('alva'));
/* a woman who already carries a child */
start('ma');lives().p=[{f:'una',m:'kolbein',day:60,s:{}}];S={cast:[]};Math.random0=Math.random;Math.random=()=>.99;nightOf('una',[]);Math.random=Math.random0;S=null;T(!pregs().length,'two fathers');
/* pages */
place('well','talk');panel('People');panel('Party');panel('');T(document.documentElement.scrollWidth<=innerWidth,'wide');
/* for a picture */
start();W.bond.jorunn=30;lives().c.push({a:'jorunn',b:'finn',s:2,d:1});bothTell('jorunn','finn','courting');talk('jorunn','well');return{bad,st}})),er);
if(process.argv[3]){await p.waitForTimeout(700);await p.screenshot({path:process.argv[3]+w+'a.png'});await p.evaluate(()=>{while(document.querySelector('#n'))document.querySelector('#n').click()});await p.waitForTimeout(700);await p.screenshot({path:process.argv[3]+w+'b.png'});await p.evaluate(()=>{back()});await p.waitForTimeout(200);await p.evaluate(()=>{panel('People')});await p.waitForTimeout(300);await p.screenshot({path:process.argv[3]+w+'c.png'})}}));await b.close()})();
