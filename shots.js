// Screenshots of the demo on both screen sizes, in dark and light mode -> shots/
// First: python3 -m http.server 8000   Then: node shots.js [screen ...]      (needs: npm i playwright)
const {chromium}=require('playwright');const fs=require('fs');
const screens=process.argv.slice(2).length?process.argv.slice(2):['start','create','story','hero','party','quests','gear','people','battle','menu'];
(async()=>{fs.mkdirSync('shots',{recursive:true});const b=await chromium.launch(process.env.CHROME?{executablePath:process.env.CHROME}:{});let bad=0;
for(const [w,h] of [[390,844],[840,900]])for(const mode of ['dark','light'])for(const s of screens){
  const p=await b.newPage({viewport:{width:w,height:h},hasTouch:true,isMobile:true});const errs=[];p.on('pageerror',e=>errs.push(String(e)));
  await p.goto(`http://localhost:8000/demo.html?screen=${s}&mode=${mode}`);await p.waitForTimeout(1500);
  const o=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);
  if(o>0)errs.push('page is '+o+'px too wide');
  await p.screenshot({path:`shots/${s}_${w}_${mode}.png`});if(errs.length){bad++;console.log(s,w,mode,errs.join(' | '))}await p.close()}
await b.close();console.log(bad?bad+' screens with problems':'all screens ok')})();
