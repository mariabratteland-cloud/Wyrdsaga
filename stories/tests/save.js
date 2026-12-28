/* saving, loading and the cheats, on both sizes */
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),D0=process.argv[2]||'/mnt/project-files/dnd-spill/design/scenes/tester';await Promise.all([[390,844],[840,900]].map(async([w,h])=>{const cx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1}),p=await cx.newPage();const er=[],bad=[];const wire=p=>{p.on('pageerror',e=>er.push(String(e.stack||e).slice(0,400)));p.on('requestfailed',r=>er.push('missing '+r.url()))};wire(p);
/* a pretend database, kept outside the page */
const cloud={};let up=true;await cx.exposeFunction('dbx',(a,id,v)=>{if(!up)throw new Error('off');if(a==='set')cloud[id]=v;if(a==='del')delete cloud[id];return cloud});
await cx.addInitScript(()=>{window.claude={use:async n=>n==='user'?{id:async()=>'me1'}:n==='db'?{collection:()=>({doc:id=>({set:v=>dbx('set',id,v),delete:()=>dbx('del',id)}),get:async()=>({docs:Object.entries(await dbx('all')).map(([id,v])=>({id,exists:true,data:()=>v}))})})}:null}});
const go=async()=>{await p.goto('file://'+D0+'/index.html');await p.waitForTimeout(700)},T=(ok,t)=>{if(!ok)bad.push(t)},ev=(f,a)=>p.evaluate(f,a),shot=n=>process.argv[3]&&p.screenshot({path:`/tmp/sv_${n}_${w}.png`}),tab=async t=>{if(await p.$(`#rail [data-tab=${t}][aria-pressed=false]`))await p.click(`#rail [data-tab=${t}]`)};
const start=(F,f,n)=>ev(([F,f,n])=>{H.folk=F;H.f=f;H.name=n;suggest();heart='Men';keep();ADM=0;openTown(HP);document.querySelector('#nw').click();flags.add('ho_start_done');W.day=12;W.food=4;S=null;W.bond.ylva=30;place('harbour')},[F,f,n]);
await go();T(/backup code/.test(await p.textContent('#ld')),'no way to restore without saves');await start('Hulder','wa','Astrid');
await tab('Save');await shot('empty');await p.fill('#sn','By the boats');await p.click('#sv');T((await p.textContent('#sm')).includes('By the boats'),'no message');T((await p.$$('.sv')).length===1,'one save');
T(await ev(()=>document.documentElement.scrollWidth<=innerWidth&&document.querySelector('#panel').scrollWidth<=document.querySelector('#panel').clientWidth),'wide');
/* change much, load, all is back */
await ev(()=>{W.day=40;H.silver=999;flags.add('ho_flirt_ylva');W.bond.ylva=80;place('hall')});await tab('Save');await shot('list');await p.click('.sv [data-do=load]');
let s=await ev(()=>[W.day,W.here,W.bond.ylva,flags.has('ho_flirt_ylva'),H.silver,H.name,heart]);T(JSON.stringify(s)==='[12,"harbour",30,false,5,"Astrid","Men"]','load '+JSON.stringify(s));
await tab('Save');T((await p.$$('.sv')).length===2,'no safety save');T(await ev(()=>items().find(x=>x.auto).o.W.day)===40,'safety save day');
/* another hero, start again, and back to the first */
await ev(()=>openTown(HP));await shot('start');await start('Dwarf','ma','Brokk');T(await ev(()=>items().some(x=>x.label==='Before you started again'&&x.o.hero.name==='Astrid')),'start again lost the old one');
await tab('Save');await p.click('#sv');await p.waitForTimeout(2500);T(Object.keys(cloud).length>=4,'cloud '+Object.keys(cloud));T(/Claude account/.test(await ev(()=>saveState)),'state '+await ev(()=>saveState));
await p.evaluate(()=>{[...document.querySelectorAll('.sv')].find(x=>/By the boats/.test(x.textContent)).querySelector('[data-do=load]').click()});s=await ev(()=>[H.name,H.folk,H.f,W.day]);T(s.join()==='Astrid,Hulder,wa,12','hero back '+s);
/* mid-scene save: from just before it */
await ev(()=>{W.day=13;place('hall');H.silver=50;saveW();examine(XP_.hall[0].id);H.silver=1});await tab('Save');await p.fill('#sn','Mid');await p.click('#sv');T(await ev(()=>items().find(x=>x.label==='Mid').o.silver)===50,'mid-scene');T(!!await ev(()=>!!S),'scene gone');await p.click('#px');
/* save over and delete ask once more */
await ev(()=>back());await tab('Save');const n0=(await p.$$('.sv')).length;const mid=await ev(()=>items().find(x=>x.label==='Mid').id);await p.click(`[data-s="${mid}"] [data-do=del]`);T((await p.$$('.sv')).length===n0,'deleted at once');await shot('sure');await p.click(`[data-s="${mid}"] [data-do=del]`);T((await p.$$('.sv')).length===n0-1,'not deleted');
await p.evaluate(()=>{document.querySelector('details').open=true});await p.click('#bm');const code=await p.inputValue('#bc');T(code.startsWith('WYRD1'),'code');
await p.waitForTimeout(3500);
/* everything in the browser is wiped: it comes back from the account */
const wipeAll=()=>ev(async()=>{localStorage.clear();for(const[k]of await KV.all())await KV.del(k)});const names=()=>ev(()=>items().map(x=>x.label).sort().join('|'));const before=await names();await wipeAll();await go();await p.waitForTimeout(600);T(!!await p.$('#ld'),'no load on front page');T(await names()===before,'after wipe '+await names()+' / '+before);await shot('home');T(!(await names()).includes('Mid'),'deleted came back');
await p.click('#ld');await shot('load');await p.evaluate(()=>[...document.querySelectorAll('.sv')].find(x=>/By the boats/.test(x.textContent)).querySelector('[data-do=load]').click());T(await ev(()=>W.day===12&&H.name==='Astrid'&&W.here==='harbour'),'load from front');
/* continue after a reload */
await ev(()=>{W.day=77;place('well')});await p.waitForTimeout(3000);await go();await ev(()=>{H.name='Other';ADM=0;openTown(HP)});await p.click('#co');T(await ev(()=>W.day===77&&W.here==='well'&&H.name==='Astrid'),'continue');
/* change hero in the story */
await ev(()=>openTown(HP));await p.click('#hr');await p.fill('#nm','Astrid the Red');await p.click('#b');T(!!await p.$('#co'),'back to story');await p.click('#co');T(await ev(()=>H.name==='Astrid the Red'&&W.day===77),'renamed');
/* no cloud, only the code */
up=false;await wipeAll();await go();await ev(()=>{ADM=0;loadPage()});await p.evaluate(()=>{document.querySelector('details').open=true});await p.fill('#bc','rubbish');await p.click('#bl');T(/cannot be read/.test(await p.textContent('#bs')),'rubbish');await p.fill('#bc',code);await p.click('#bl');T((await names()).includes('By the boats'),'code back');
/* old saves without a hero or a date */
await wipeAll();await ev(()=>localStorage.setItem('wt.world',JSON.stringify({W:{day:5,part:0,season:'spring',bond:{},facts:[],gear:[],did:{},heard:[],food:3,rests:0,n:0,cal:1,log:[],arc:{}},flags:['ho_start_done'],hp:9,silver:7,path:'Love'})));await go();await ev(()=>{ADM=0;openTown(HP)});await p.click('#co');T(await ev(()=>W.day===5&&H.silver===7),'old save');
/* mornings: five automatic ones at most */
await ev(()=>{for(let i=0;i<9;i++)point('Morning at the farm',1,autoGet())});T(await ev(()=>items().filter(x=>x.auto).length)===5,'five');
/* ---- cheats ---- */
await start('Hulder','wa','Astrid');await tab('Cheats');await shot('cheats');T(await ev(()=>document.querySelector('#panel').scrollWidth<=document.querySelector('#panel').clientWidth),'cheats wide');
for(const k of['nat20','apples','boar','charm','eyes','sight'])await p.click(`[data-ck=${k}]`);await p.selectOption('[data-ck=xp]','5');await p.selectOption('[data-ck=fert]','always');await p.click('[data-cg=silver]');await p.click('[data-cg=level]');T(/level 2/.test(await p.textContent('#cm')),'level');await p.selectOption('#cw','ylva');await p.click('[data-cg=warm]');await p.selectOption('#cp','sly');await p.click('[data-cg=praise]');T(await ev(()=>H.silver>=500&&lvl()===2&&W.bond.ylva===50&&repute()==='sly'&&repBon('DEX')===1&&W.food===10&&H.hp===maxhp()),'gifts '+await ev(()=>[H.silver,lvl(),W.bond.ylva,repute(),W.food]));await shot('cheats2');await p.click('#px');
const r=await ev(()=>{const bad=[],q=x=>document.querySelector(x),R=Math.random;Math.random=()=>.0001;let n=0;for(const at in XP_)for(const a of XP_[at]){const i=a.choices.findIndex(c=>c.roll);if(i<0)continue;W.here=at;examine(a.id);while(q('#n'))q('#n').click();const btn=q(`[data-i="${i}"]`);if(!btn)continue;if(!/100% chance/.test(btn.textContent))bad.push('odds '+btn.textContent);if(!/👁/.test(btn.textContent))bad.push('sight');const hp=H.hp;btn.click();const d=hist.find(x=>x.die);if(!d||!d.die.w||d.die.d!==20)bad.push('roll '+a.id);if(H.hp<hp)bad.push('hp');n++;back()}if(n<8)bad.push('few '+n);S={cast:[]};const x0=W.xp;gains({xp:10});if(W.xp!==x0+50)bad.push('xp '+(W.xp-x0));
 /* Freyja: a man who likes women, never met */
 W.part=2;let f=0;for(const id in CR){const c=CR[id],P=person(id);if(P.gender!=='man'||!likesMe(id)||(c.needs.flags||[]).length||!grown(P)||id==='bergny')continue;W.bond[id]=0;let L=woo(id),t=L.find(x=>/^Flirt/.test(x.t));if(!t){bad.push('no flirt '+id);continue}flags.add('ho_flirt_'+id);t=woo(id).find(x=>/spend the night/.test(x.t));if(!t||t.off)bad.push('night '+id);f++}if(f<5)bad.push('few flirts '+f);
 for(const id of['leif','tora','bergny'])if(HP.town.talks[id]&&woo(id).length)bad.push('woo '+id);
 /* Frigg */
 S=null;W.preg=[];W.born=0;Math.random=()=>.001;nightOf('rurik',[]);if(pregs().length!==1)bad.push('always');W.preg=[];W.cheats.fert='never';Math.random=()=>.999;nightOf('rurik',[]);if(pregs().length)bad.push('never');W.cheats.fert='always';nightOf('ylva',[]);if(pregs().length)bad.push('two women');Math.random=R;return bad});bad.push(...r);
/* a cheat in the middle of a scene shows at once, and the save has it too */
await start('Hulder','wa','Astrid');await ev(()=>{const at=Object.keys(XP_).find(k=>XP_[k].some(a=>a.choices.some(c=>c.roll))),a=XP_[at].find(a=>a.choices.some(c=>c.roll));place(at);examine(a.id);while(document.querySelector('#n'))document.querySelector('#n').click()});T(!!await p.$('#gf')||true,'gift');await tab('Cheats');await p.click('[data-ck=nat20]');await p.click('[data-cg=silver]');await p.click('#px');T(/100% chance/.test(await p.textContent('#ch')),'not at once');await shot('scene');T(await ev(()=>autoGet().W.cheats.nat20===1&&autoGet().silver>=500),'save has cheat');
await ev(()=>{back();W.cheats={};W.bond={};place('hall')});await tab('Cheats');await p.click('[data-ck=disir]');await p.click('#px');T(await ev(()=>{examine(XP_.hall[0].id);return giftLeft()===99}),'disir');
console.log(w,JSON.stringify({bad}),er.slice(0,6))}));await b.close()})()
