const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:390,height:844}});let n=0;
await p.route(/i_menu\.webp/,r=>n++<2?r.abort():r.continue());const port='file:///tmp/tcopy/index.html';await p.goto(port);await p.waitForTimeout(1500);
await p.evaluate(()=>{const i=new Image();i.src='img/rot/i_menu.webp';i.id='zz';document.body.append(i);const j=new Image();j.src='img/mood/two_00.webp#calm1';j.id='yy';document.body.append(j)});
await p.waitForTimeout(4000);console.log(n,await p.evaluate(()=>[zz.naturalWidth,zz.src,yy.naturalWidth,yy.src,!!document.querySelector('#oops')]));await b.close()})()
