/* morning, afternoon, evening and night: waiting, who is out, walks, saving, and children asleep */
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();await Promise.all([[390,844],[840,900]].map(async([w,h])=>{const p=await b.newPage({viewport:{width:w,height:h}});p.setDefaultTimeout(5000);const er=[];p.on('pageerror',e=>er.push(String(e.stack||e).slice(0,300)));p.on('requestfailed',r=>er.push('missing '+r.url()));await p.goto('file:///tmp/tcopy/index.html');await p.waitForTimeout(400);
await p.evaluate(()=>{window.go_=()=>{S=null;openTown(HP);document.querySelector('#nw').click();flags.add('ho_start_done');S=null;W.day=9;W.part=0;W.food=5;W.bond={njal:20};W.night=9;place('home','camp')}});
await p.evaluate(()=>go_());await p.click('[data-v=camp] [data-go=wait]');await p.waitForTimeout(300);await p.screenshot({path:`/tmp/dt_wait_${w}.png`});
for(const [k,n] of[['aft','Afternoon'],['eve','Evening'],['late','Night']]){await p.evaluate(()=>place('home','camp'));await p.click('[data-v=camp] [data-go=wait]');await p.click(`[data-v=wait] [data-r=${k}]`);const t=await p.textContent('.hdr');if(!t.includes(n))er.push('header '+k+' '+t);await p.waitForTimeout(250);await p.screenshot({path:`/tmp/dt_${k}_${w}.png`});await p.evaluate(()=>{place('well')});await p.waitForTimeout(250);await p.screenshot({path:`/tmp/dt_well_${k}_${w}.png`})}
console.log(w,await p.evaluate(()=>{const bad=[],q=x=>document.querySelector(x),T=(ok,t)=>ok||bad.push(t),out={};
/* the three kinds of waiting are only offered when they are still ahead */
const L=()=>[...document.querySelectorAll('[data-v=wait] [data-r]')].map(x=>x.dataset.r).join();
go_();T(L()==='aft,eve,late,long','m '+L());q('[data-v=wait] [data-r=aft]').click();T(L()==='eve,late,long','a '+L());q('[data-v=wait] [data-r=eve]').click();T(L()==='late,long','e '+L());q('[data-v=wait] [data-r=late]').click();T(L()==='long','n '+L()+W.part+W.late);
/* saved and loaded at night, and at the afternoon */
const o=JSON.parse(JSON.stringify(autoGet()));play(o);T(isNight()&&partName()==='Night','load night');
q('[data-r=long]')||place('home','camp');q('[data-v=wait] [data-r=long]').click();T(W.day===10&&W.part===0&&!W.late&&partName()==='Morning','morning '+[W.day,W.part,W.late]);
rest('aft');play(JSON.parse(JSON.stringify(autoGet())));T(W.part===1,'load afternoon');
/* who is out */
const P=[[0,0],[1,0],[2,0],[2,1]];for(const x of HP.town.places)for(const [i,[a,l]] of P.entries()){W.part=a;W.late=l;const r=present(x[0]);(out[x[0]]=out[x[0]]||[]).push(r.F.length+'+'+r.more);if(l&&r.F.some(id=>!grown(person(id))))bad.push('child awake '+x[0]);place(x[0]);const t=q('#m').innerText;if(/undefined|null|NaN/.test(t))bad.push('text '+x[0]+i)}
/* a walk in each part of the day, every text */
let n=0;for(const x of HP.town.places)for(const [a,l] of P)for(let k=0;k<6;k++){W.day++;W.part=a;W.late=l;W.here=x[0];place(x[0]);const b0=q('[data-walk]');if(!b0){bad.push('no walk '+x[0]);continue}b0.click();for(let g=0;g<9&&S;g++)(q('#x')||q('#n')).click();n++;place(x[0]);if(q('[data-walk]'))bad.push('walk twice '+x[0]);
 if(!l){a===2?W.late=1:W.part=a+1;place(x[0]);if(!q('[data-walk]'))bad.push('no new walk '+x[0])}}
/* own children sleep at night; time that passes ends in a morning */
W.kids=[{name:'Tjorvi',gender:'boy',day:W.day-1500,by:'njal',t:{brave:2,kind:1},g:{}}];W.part=2;W.late=1;place('home');T(/Is asleep/.test(q('#m').textContent),'child awake');W.kids=[];const s=pass(30);T(W.part===0||W.part===2&&!W.late,'pass '+W.part+W.late);S=null;
/* old saves had no late */
return JSON.stringify({bad:[...new Set(bad)].slice(0,12),n,out})}),er.slice(0,6))}));await b.close()})()
