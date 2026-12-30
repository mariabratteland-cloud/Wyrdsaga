// every person in every scene whose picture is not drawn
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage();await p.goto('file:///tmp/tcopy/index.html');await p.waitForTimeout(400);
console.log(await p.evaluate(()=>{const o={};for(const pk of P)for(const s of pk.scenes){S=s;try{pics()}catch(e){continue}for(const c of s.cast){const u=cur[c.id];if(u&&!/^img\/mood|^data:/.test(u)){const k=c.id+' | '+c.name+' | '+c.gender+' | '+c.age+' | '+c.being+' | '+c.role+' | '+u;(o[k]=o[k]||[]).push(pk.pack+':'+s.id)}}}
for(const i in HP.town.talks){const u=pimg(i);if(u&&!/^img\/mood/.test(u))o['TALK '+i+' '+u]=[]}
return Object.entries(o).map(([k,v])=>k+'  ['+[...new Set(v)].slice(0,3).join(', ')+(v.length>3?' +'+(v.length-3):'')+']').join('\n')}));await b.close()})()
