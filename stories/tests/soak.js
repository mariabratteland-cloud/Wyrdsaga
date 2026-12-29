/* somebody who plays and presses everything: real clicks on random buttons, in both stories, also tabs, cheats, saves and loads, back and leave. Everything that throws an error is written down */
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const SEC=+process.argv[2]||55;await Promise.all([[390,844],[840,900],[390,844],[840,900]].map(async([w,h],n)=>{const p=await b.newPage({viewport:{width:w,height:h}});const er=[];p.on('pageerror',e=>er.push(String(e.stack||e).slice(0,400)));p.on('requestfailed',r=>er.push('missing '+r.url().slice(-60)));p.on('dialog',d=>d.accept());
await p.goto('file:///tmp/tcopy/index.html');await p.waitForTimeout(500);
const r=await p.evaluate(async([sec,n])=>{const t0=Date.now(),c={},bad=new Set();let k=0,last='',same=0;const vis=e=>e.id==='bk'?!e.disabled&&e.getBoundingClientRect().height>0:e.offsetParent&&!e.disabled&&e.getClientRects().length;
matchMedia=()=>({matches:true});
const sel='#m button,#m [role=button],#bk:not([disabled])';const recent=[];
while(Date.now()-t0<sec*1000){k++;if($('#oops')){bad.add('OOPS '+localStorage.getItem('wt.problem')+' AFTER '+recent.slice(-6).join(' > '));$('#oops').remove()}
 const open=document.querySelector('#panel:not([hidden])');let B=[...(open?document.querySelectorAll('#panel button,#panel summary,#bk'):document.querySelectorAll(sel))].filter(vis);
 if(!open&&Math.random()<.04)B=[...document.querySelectorAll('[data-tab]')].filter(vis);
 if(!B.length){const x=document.querySelector('#px')||document.querySelector('[data-tab]');if(!open&&!document.querySelector('[data-tab]')?.offsetParent){same=0;if([...document.querySelectorAll(sel)].filter(vis).length)continue}if(!x||++same>4){bad.add('stuck '+(S?S.id+' '+S.k:m.innerText.slice(0,80)));home();same=0;continue}x.click();continue}same=0;
 let e=B[Math.floor(Math.random()*B.length)];if(/Forget old|Delete|Start again|^‹? ?Back$|Leave|front page/i.test(e.innerText.trim())&&Math.random()<.85)continue;if(/bm|bl/.test(e.id)&&Math.random()<.8)continue;
 recent.push((S?S.id+'.'+S.k:W?W.here:'-')+':'+e.innerText.slice(0,30).replace(/\n/g,' '));
 e.click();const t=m.innerText+(document.querySelector('#panel')||{innerText:''}).innerText,z=t.match(/.{0,50}(\{\w|undefined|\[object|NaN).{0,40}/);if(z)bad.add('text '+z[0]+' in '+recent.at(-1));if(document.documentElement.scrollWidth>innerWidth+1)bad.add('wide '+recent.at(-1));if(S)c[S.id]=1;
 if(n>1&&k%400===0&&W){W.day+=60}if(k%15===0)await new Promise(r=>setTimeout(r,0))}
 return{k,scenes:Object.keys(c).length,day:W&&W.day,bad:[...bad].slice(0,12)}},[SEC,n]).catch(e=>String(e).slice(0,500));
console.log(w,JSON.stringify(r),[...new Set(er)].slice(0,5))}));await b.close()})()
