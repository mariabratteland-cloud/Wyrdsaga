/* a party can be chosen at any time of the day: the evening comes, and it ends with one long rest and a new day */
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();await Promise.all([[390,844],[840,900]].map(async([w,h])=>{const p=await b.newPage({viewport:{width:w,height:h}});p.setDefaultTimeout(5000);const er=[];p.on('pageerror',e=>er.push(String(e.stack||e).slice(0,300)));await p.goto('file:///tmp/tcopy/index.html');await p.waitForTimeout(400);
await p.evaluate(()=>{window.go_=(part,food,bond)=>{S=null;openTown(HP);document.querySelector('#nw').click();flags.add('ho_start_done');S=null;W.day=9;W.part=part;W.food=food;W.bond=bond;W.night=null;place('home','camp')}});
await p.evaluate(()=>go_(0,5,{ylva:20,njal:20}));await p.waitForTimeout(300);await p.evaluate(()=>document.querySelector('#pa_').scrollIntoView({block:'center'}));await p.screenshot({path:`/tmp/pd_menu_${w}.png`});
await p.click('#pa_');await p.waitForTimeout(300);await p.screenshot({path:`/tmp/pd_party_${w}.png`});
console.log(w,await p.evaluate(()=>{const bad=[],q=x=>document.querySelector(x),T=(ok,t)=>ok||bad.push(t);const off=r=>[...document.querySelectorAll('button[disabled]')].some(x=>r.test(x.textContent));let nights=0;
const end=k=>{for(let g=0;g<60&&S;g++){if(q('#x')){q('#x').click();continue}if(q('#n')){q('#n').click();continue}const c=[...document.querySelectorAll('[data-i]')].filter(x=>!x.disabled);if(!c.length){bad.push('stuck '+S.id);break}if(S.id!=='party')nights++;(c[k]||c[0]).click()}T(!S,'never ends')};
T(S&&S.id==='party','no party');T(W.part===2,'not evening');T(/Then the sun goes down/.test(q('#pa').innerText),'no evening text');
/* leave: everything is as before */
const lv=[...document.querySelectorAll('button')].find(x=>/Leave/.test(x.textContent)&&x.offsetParent);T(lv,'no leave');if(lv){lv.click();if(S&&lv.isConnected)lv.click();T(!S&&W.part===0&&W.food===5&&!W.sleep&&W.day===9&&W.party==null,'leave '+JSON.stringify([W.part,W.food,W.sleep,W.day,W.party]))}
for(let k=0;k<6;k++)for(const part of[0,1,2]){go_(part,[2,3,9][k%3],{ylva:60,rurik:60,njal:20,vigdis:60});H.hp=1;const f=W.food;q('#pa_').click();end(k);T(W.day===10&&W.part===0&&!W.sleep,'day '+[k,part,W.day,W.part,W.sleep]);T(W.food>=f-2&&H.hp===maxhp(),'food '+[f,W.food,H.hp]);T(items()[0].label==='Long rest'&&items()[0].o.W.day===10,'no autosave');T(W.here==='home','where '+W.here);
 place('home','camp');T(off(/Have a party.*tired/),'no pause')}
/* the page is closed when the party is over, before Go on */
go_(0,5,{ylva:20});q('#pa_').click();for(let g=0;g<30&&!q('#x');g++)(q('#n')||q('[data-i]')).click();const o=JSON.parse(JSON.stringify(autoGet()));play(o);T(W.day===10&&!W.sleep&&W.party===9&&H.hp===maxhp(),'reload '+[W.day,W.sleep,W.party]);
/* somebody may still ask to stay the night, after the party and before the morning */
{const A=asks;asks=()=>({id:'askt',title:'T',at:'home',where:['farm'],needs:{},cast:[],start:'a',steps:{a:{text:'Somebody stays behind.',choices:[{t:'Yes',k:'do',win:{text:'Good.',effects:{}}}]}}});go_(0,5,{ylva:60});q('#pa_').click();nights=0;end(0);T(nights===1&&W.day===10&&W.night===9&&!W.sleep,'night after party '+[nights,W.day,W.night]);asks=A}
/* waiting for the evening, and nothing says come back */
go_(0,5,{ylva:20});q('[data-r=eve]').click();T(W.part===2&&!q('[data-r=eve]')&&q('#pa_'),'wait');go_(0,1,{ylva:20});T(off(/Have a party.*2 food/),'food rule');
return JSON.stringify({bad:[...new Set(bad)].slice(0,12),nights})}),er.slice(0,4))}));await b.close()})()
