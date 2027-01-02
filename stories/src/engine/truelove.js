/* ---- TRUE LOVE (Mawk): the golden wind, two who never grow old, and how their story ends ---- */
/* gold dust in the picture. 'glitter' drifts through the room, 'swirl' goes around the two of them */
let glitOn='';
function glit(fx){const st=$('#st');if(!st)return;const mode=fx==='glitter'||fx==='swirl'?fx:'';let c=st.querySelector('canvas');if(c&&glitOn===mode)return;if(c)c.remove();glitOn=mode;if(!mode)return;
 c=document.createElement('canvas');c.setAttribute('aria-hidden','true');st.querySelector('.fxl').append(c);const w=st.clientWidth,h=st.clientHeight,d=Math.min(2,devicePixelRatio||1),g=c.getContext('2d'),R=Math.random,sw=mode==='swirl';c.width=w*d;c.height=h*d;g.scale(d,d);
 const s=document.createElement('canvas');s.width=s.height=32;const q=s.getContext('2d'),gr=q.createRadialGradient(16,16,0,16,16,16);gr.addColorStop(0,'#fffbe6');gr.addColorStop(.18,'#ffe08a');gr.addColorStop(.5,'#f0a83055');gr.addColorStop(1,'#f0a83000');q.fillStyle=gr;q.fillRect(0,0,32,32);
 const P_=Array.from({length:sw?280:130},()=>({a:R()*6.28,r:.55+R()*.6,y:R(),x:R(),v:.5+R(),p:R()*6.28,z:3+R()*R()*13})),still=matchMedia('(prefers-reduced-motion:reduce)').matches;let t0;
 const draw=now=>{if(!c.isConnected)return;t0=t0==null?now:t0;const t=(now-t0)/1000,on=still?1:Math.min(1,t/1.2);g.clearRect(0,0,w,h);g.globalCompositeOperation='lighter';
  for(const o of P_){let x,y,z=o.z,a=.45+.55*Math.sin(t*4*o.v+o.p);if(sw){const k=o.a+t*1.9*o.v;y=((o.y-t*.09*o.v)%1+1)%1;const r=o.r*(.24+.2*(1-Math.abs(y-.5)));x=w/2+Math.cos(k)*r*Math.min(w*1.15,h*1.3);y=h*(1.05-y*1.1)+Math.sin(k)*h*.07;const f=(Math.sin(k)+1)/2;z*=.55+f*.75;a*=.45+f*.55}else{x=((o.x+t*.06*o.v)%1.1-.05)*w;y=((o.y+Math.sin(t*.7*o.v+o.p)*.05-t*.012*o.v)%1+1)%1*h}g.globalAlpha=Math.max(0,a)*on;g.drawImage(s,x-z,y-z,z*2,z*2)}
  if(!still)requestAnimationFrame(draw)};requestAnimationFrame(draw)}
const loveOn=()=>W.spouse==='toste'&&flags.has('ho_true_love'),lastDay=()=>loveOn()?LAST*2.5:Math.max(LAST,kinYears());
/* who grows up and makes them grandparents: their own (or adopted) children first, otherwise somebody they helped to raise */
const oldest=()=>(W.kids||[]).map((k,i)=>[k,i]).sort((a,b)=>kage(b[0])-kage(a[0]))[0];
const used=()=>new Set([...Object.keys(HP.town.talks).map(k=>first(k)),...(W.kids||[]).map(k=>k.name),...lives().k.map(k=>k.name),...HP.scenes.flatMap(s=>s.cast.map(c=>String(c.name||'').split(' ')[0]))]);
const freeName=L=>L.filter(n=>!used().has(n)&&n!==called())[0]||L[0];
/* Ubbe may have married Alva already. Then it is their son Thorir who grows up, and who asks */
const thorir=()=>{const d=W.arc&&W.arc[ARC.findIndex(a=>a[4].includes('ho_au3'))];return d==null?0:Math.floor((W.day-d)/YEAR)};
function grower(){const o=oldest();if(o)return kage(o[0])>=21?{own:1,i:o[1],c:{...kidCast(o[0],o[1]),id:'gk'},girl:o[0].gender==='girl'}:null;if(pregs().length||W.day-W.wed<20*YEAR)return null;const id=flags.has('ho_leif_home')&&yrs('leif')>=12?'leif':flags.has('ho_rurik1_done')&&yrs('tora')>=14?'tora':'ubbe';if(id==='ubbe'&&flags.has('ho_au1'))return thorir()<21?null:{own:0,id:'thorir',c:{id:'gk',name:'Thorir',gender:'man',being:'human',role:'son of Alva and Ubbe',age:thorir(),pic:'a9_2',fixed:1},girl:false};const p=person(id);return{own:0,id,c:{...p,id:'gk',name:first(id),fixed:1,...(p.pic?{pic:p.pic}:{})},girl:p.gender==='woman'}}
const mate=g=>{const k=W.kin;return{id:'gs',name:k.name,gender:g.girl?'man':'woman',age:g.c.age>30?30:Math.max(20,g.c.age),being:'human',role:g.girl?'boat builder':'weaver',pic:g.girl?'a9_4':'a4_2',fixed:1}};
const tsteps=(id,title,cast,steps)=>({id,title,adult:true,where:['farm'],needs:{},cast:[...cast,person('bergny')],start:Object.keys(steps)[0],steps});
const to=(o,next)=>{o.win.next=next;return o};
function trueLove(){if(W.spouse!=='toste')return null;if(!flags.has('ho_true_love'))return flags.has('ho_wind_declined')?null:HP.scenes.find(s=>s.id==='ho_true_love');if(flags.has('ho_tl_end'))return null;const g=grower();if(!g)return null;
 if(!W.kin)W.kin={name:freeName(g.girl?['Sigurd','Ottar','Hallvard','Kjartan']:['Solveig','Asta','Ingrid','Thyra']),day:W.day,i:g.i};
 if(g.own&&!flags.has('ho_tl_match'))return matchScene(g);if(W.kin.wed&&W.day<W.kin.wed+480)return null;return grandScene(g)}
/* the child brings somebody home. Both of them are grown up */
function matchScene(g){const t=person('toste'),kd=h=>({kid:{i:g.i,h}}),sc_=mate(g),wk=sc_.gender==='man'?'builds boats':'weaves sails';
 return tsteps('ho_tl_match','Somebody Behind the Storehouse',[g.c,sc_,t],{
 a:{pic:'p1_1',day:false,fx:'fire',text:`{gk.name} is ${g.c.age} years old now, and has a boat of {gk.his} own. This evening {gk.he} has come home for supper with clean nails. Your aunt notices it before anybody else. "Who is it?" asks Bergny, before {gk.name} has even sat down.

It turns out that somebody is standing outside, behind the storehouse, and has been standing there for quite some time. {gs.His} name is {gs.name}. {gs.He} is from the next bay, and {gs.he} ${wk}. {gs.He} has not dared to knock.

Toste has become quite silent. He knows all about standing outside a door like that. He gets up, takes the best cup down from the shelf and fills it right to the edge. "Come in," he calls out into the dark. "Mind the goat."

{gk.name} looks at you, and {gk.his} ears are bright red. "We want to get married," {gk.he} says.`,choices:[
  to(ch('Get up, and give both of them a hug',`{gs.name} is as stiff as a plank at first. Then {gs.he} lets out {gs.his} breath, and hugs you back so hard that you lose yours. "I thought that you would ask me about silver," {gs.he} says into your shoulder.

"We are not that sort of family," says your aunt. "Do you eat fish?" There is a new chair at the table that evening. Nobody has to fetch it. Toste made it last winter, just in case.`,{...kd(8),xp:15}),'wed'),
  to(ch('Ask {gs.name} what {gs.he} likes best about {gk.name}',`{gs.name} thinks about it for so long that {gk.name} begins to look worried. "{gk.He} never pretends," {gs.he} says at last. "When {gk.he} is happy, one can hear it from the harbour. And when {gk.he} is angry, one can hear it from my bay."

"Yes," you say, "that is {gk.him}." You move over on the bench, so that there is room for one more.`,{...kd(8),xp:15}),'wed'),
  to(ch('Let Toste ask the questions',`Toste puts down his spoon. He looks at {gs.name} with a very serious face. He has only got one question, he says, but it is an important one. "Do you steal the blanket?"

{gs.name} looks at {gk.name}, and then down at the table. "Yes," {gs.he} says honestly. "Good," says Toste, and fills up {gs.his} cup. "Then neither of you will ever sleep too long." He looks at you across the table, and winks.`,{...kd(6),people:[{id:'toste',bond:6}],xp:15}),'wed')]},
 wed:{pic:'p5_2',day:true,text:`They are married in the meadow below the hall, while the grass is still green. The two families race up the hill, and your aunt, who is far too old for it, uses her elbows and wins.

In the evening you dance with Toste. One of the guests from the next bay is watching you. "How nice that {gk.name} has a brother and a sister who can dance," he says to Bergny.

"That is not {gk.his} brother," says your aunt. The guest looks at Toste's fair braids, and at your smooth face, and counts on his fingers. He gets it wrong, and starts again. "It must be the sea air," he says at last.

"It is the soup," says Bergny.`.replace('a brother and a sister',heroW()?'a brother and a sister':'two brothers').replace('That is not {gk.his} brother','Those are not {gk.his} '+(heroW()?'brother and sister':'brothers')),choices:[
  ch('Dance until the lamps burn down',`You dance until the drum breaks, and then you go on without it. Toste sings the tune into your ear, warm and a little crooked. Over by the well stand {gk.name} and {gs.name}, holding hands, and believe that nobody can see them.

"Did we look like that?" asks Toste. "You did," you say. "You still do." The two young ones move into a house by the harbour. It is so close that you can shout to each other, and you do.`,{flags:['ho_tl_match'],people:[{id:'toste',bond:8}],xp:20,kin:1,log:`${g.c.name} was married to ${sc_.name}, and moved into a house so close that you can shout to each other.`},'do'),
  ch('Take {gk.name} aside, and say what you have wanted to say',`You had thought of something long and wise. When you stand there, it is gone. "You were so small," you say. "You could sleep in the bread basket."

"I know," says {gk.name}. "You say it every year." Then {gk.he} puts {gk.his} arms around you, and you stand like that until somebody shouts for the bride and the groom. They move into a house by the harbour. It is so close that you can shout to each other, and you do.`,{...kd(12),flags:['ho_tl_match'],xp:20,kin:1,log:`${g.c.name} was married to ${sc_.name}, and moved into a house so close that you can shout to each other.`},'talk')]}})}
/* the first grandchild, and the evening by the fire. This is where the story ends */
function grandScene(g){const t=person('toste'),s_=mate(g),k=W.kin;k.baby=k.baby||(Math.random()<.5?'girl':'boy');const bn=k.bn=k.bn||freeName(k.baby==='girl'?['Signy','Embla','Runa','Hild']:['Audun','Orm','Torstein','Vidar']),gb={id:'gb',name:bn,gender:k.baby==='girl'?'woman':'man',age:0,being:'baby',fixed:1,kid:k.gkid||(k.gkid=g.own&&W.kids[g.i]?{name:bn,gender:k.baby,day:W.day,hair:seenHair(W.kids[g.i]),skin:skinKid(W.kids[g.i]),kin:kinKid(W.kids[g.i])}:{name:bn,gender:k.baby,day:W.day,hair:'gald'[Math.floor(Math.random()*4)]})},m=g.girl?'gk':'gs',f=g.girl?'gs':'gk',gr=heroW()?'grandmother':'grandfather',own=g.own;
 const hold=(o)=>to(o,'fire');
 return tsteps('ho_tl_grand','A Fire by the Water',[g.c,s_,gb,t],{
 a:{pic:'p1_1',day:false,fx:'fire',text:`${own?'':`{gk.name}${g.id==='thorir'?', the son of Alva and Ubbe,':''} has grown up, and has a house by the harbour, and is married to {gs.name}. Last winter {gk.he} came to see you, and turned {gk.his} hat around and around in {gk.his} hands. "The child is going to need somebody to spoil it," {gk.he} said. "And you two were always the ones who had a chair free for me. Will you be the grandparents?" Toste had to go out and talk to the goat for a while. But he nodded all the way to the door.

`}Tonight there is a light in the house by the harbour, and nobody in the family is asleep. {${m}.name} is having her first child.

You and Toste are sitting on the bench outside the door. He has tuned the fiddle four times. He has asked you eleven times if it usually takes this long. He has walked down to the water and back again so often that there is a path in the grass.

"It takes the time it takes," you say, for the eleventh time.

And then you hear it. It is a small sound, thin and absolutely furious.

The door flies open. {${f}.name} is standing there with {${f}.his} hair straight up. "It is a ${k.baby}!" {${f}.he} shouts. "{gb.He} is angry with everybody!"

"Then {gb.he} takes after Bergny," says Toste, and bursts into tears.`,choices:[
  hold(ch('Take the child in your arms',`{${m}.name} is lying in the bed, pale and proud, and holds out a small bundle to you. It weighs almost nothing. It looks at you with one eye, as if it was not quite sure about you yet.

"This is your ${gr}," {${m}.name} says to it. "And this is {gb.name}." A tiny hand comes out of the blanket. It finds your finger, and closes around it, and it does not let go for the rest of the evening.`,{xp:20})),
  hold(ch('Let Toste hold {gb.him} first',`He sits down before he dares to take the bundle. He holds it as if it was made of light. "Good evening," he whispers. "I am Toste. I sing a little."

Then he sings. It is the one about the troll that cannot find anybody with enough teeth. The child stops crying in the middle of the first verse and listens. "{gb.He} has not got any either," says Toste, quite overcome. "What is {gb.his} name?" "{gb.Name}," says {${m}.name}. He tries it out, very softly, until it fits the tune.`.replace('{gb.Name}',bn),{people:[{id:'toste',bond:15}],xp:20})),
  hold(ch('Ask what the child is going to be called',`"{gb.name}," say {gk.name} and {gs.name} at the same time. They look at each other. It is plain to see that they have quarrelled about it all winter, and that both of them believe that they have won.

"{gb.name}," you say to the bundle. It sneezes. Your aunt leans over your shoulder. She has held every single child in this family, and she looks this one over from top to toe. "Good," says Bergny. "That one we will keep."`,{xp:20}))]},
 fire:{pic:'p4_3',day:false,fx:'fire',text:`Late in the evening, when all the others have fallen asleep where they were sitting, you and Toste make a fire down by the water. It is a clear, quiet night. You share a log, and a blanket, and what is left of the honey cake.

"Grandfather," says Toste. He tastes the word. "Grandfather Toste. It sounds like somebody with a bad back."

"Have you got a bad back?" you ask. He moves his shoulders, and listens. "No," he says. He sounds almost disappointed.

You look at him in the light from the fire. There are the fair braids and the crooked nose, and there is not one line in his face that was not there on the day you were married. He is looking at you in the same way.

"Grelod asked me today what you wash your face with," he says. "And {gk.name} has got a wrinkle. Here." He points between his eyebrows. "I have carried {gk.him} on my shoulders. And now {gk.he} has got a wrinkle, and you have not."

For a while there is only the sound of the fire. "We are never going to grow old, are we?" you say.

"No," says Toste. "I do not think that we are."`,choices:[
  to(ch('Say that he must learn to walk with a stick, or people will talk',`He gets up at once. He finds a piece of driftwood, bends his back and limps around the fire. "Oh, my knee," he groans. "In my day the herring was much bigger!" He steps on the end of the blanket, and sits down in the water.

Then you have to show him how it is really done. You take the other stick. Two people who will never grow old hobble around a fire in the middle of the night, and complain about the young, and each time one of you manages to stop laughing, the other one says "Oh, my knee" again.`,{people:[{id:'toste',bond:20}],xp:30},'do'),'end'),
  to(ch('Ask him if he has ever been sorry that he shared it with you',`"Once," says Toste. Your heart stops. "It was the winter when you wanted to learn to play the fiddle."

It takes a moment. Then you hit him with the honey cake, and he laughs so much that he falls backwards off the log, and he takes the blanket and you with him. You lie there in the sand and gasp for air. "I carried it alone for such a long time," he says up to the stars, when he can speak again. "It was so heavy that I thought it was a curse. It was only that it was made for two."`,{people:[{id:'toste',bond:22}],xp:30}),'end'),
  to(ch('Ask him what the two of you are going to do for the next hundred years',`He counts on his fingers. "The roof," he says. "The gate. I owe Njal a fish. And then I have thought that I would learn to cook porridge."

"NO!" you say. It comes out so loudly that a seal dives. Toste looks at you, deeply hurt. Then the corner of his mouth begins to shake, and then yours does, and then neither of you can stop. "A hundred years," he gasps, "is not enough," and you have to hold on to each other so as not to fall into the fire.`,{people:[{id:'toste',bond:20}],xp:30}),'end')]},
 end:{pic:'p4_3',day:false,text:'',parts:[
  {pic:'p4_3',day:false,fx:'fire',text:`You laugh until the gulls wake up and complain. And then, while you are both sitting there and drying your eyes, you feel it on your neck.`},
  {pic:'p4_3',day:false,fx:'swirl',text:`It is a wind, and it is warm, although it is the middle of the night. It smells of grass and honey, and it is full of gold.

It goes around the fire once, and then around the two of you, around and around, just as it did the first time. Then it goes on up from the beach, towards the house where somebody very small is asleep, only to have a look.

"LOVELY WEATHER!" shouts your aunt from a window hatch. "NOW GO TO BED!"

Toste leans his head against yours. "True love," he says. He tastes that word, too. "She was not drunk after all, the one with the geese."`},
  {pic:'p1_4',day:true,fx:'glitter',text:`In Alder Bay they still tell the story of the two who lived in the house on the hill, and never grew old. Some people say that it is only a story. Others say that they have heard a fiddle on clear nights, and two people laughing.

But sometimes, on a quite ordinary day, a warm wind comes in from the sea, and there is something in it that glitters. Then people put down what they have in their hands. They look up, and they smile, and they do not know why.

"Lovely weather," they say to each other.`}],choices:[
  ch('Put one more piece of wood on the fire','The fire takes hold of it, and burns up again. There is no hurry with anything.',{flags:['ho_tl_match','ho_tl_end'],log:`${bn} was born, your first grandchild${own?'':', in every way that matters'}. You and Toste laughed by the fire until your aunt told you to go to bed.`},'do')]}})}
/* the last page. The player may go on living there if they want to */
function endPage(){S=null;W.here=null;saveW();const y=yearNo();m.innerHTML=`<div class="home"><div class="tw" id="st" style="background-image:url(img/place/p4_3.webp);height:300px"><div class="fxl"></div></div><div class="in"><h1 class="sec" style="font-size:38px;margin-top:6px">The End</h1><p style="color:var(--tx)">This was the saga of ${esc(H.name||'you')} and Toste Fjallsmed, and of true love. It is year ${y} in Alder Bay now, and neither of you has grown one day older since the golden wind came to stay.</p>${(W.log||[]).length?`<h2 class="sec">Your saga</h2><ul>${W.log.map(x=>`<li>${cap(when(x.d))}: ${esc(x.t)}</li>`).join('')}</ul>`:''}<div class="list"><button class="wood go" id="kp"><img src="img/rot/i_home.webp" alt=""><span>Go on living in Alder Bay<small>The story is over, but your days are not</small></span></button><button class="wood" id="al"><img src="img/rot/i_saga.webp" alt=""><span>All stories</span></button></div></div></div>`;scrollTo(0,0);glitOn='';glit('glitter');$('#kp').onclick=town;$('#al').onclick=home}
/* what people say about two who do not change */
const PART_LOVE=['People grow a little older, all of them, except for two. Grelod has asked Toste what the two of you wash your faces with. "Happiness," he said, "and a little goat butter." Half the village smells of goat now.','A trader who was here many years ago came back. He looked at you, and then at Toste, and then he put down his ale and said that he would not have any more today. "Same table," he mumbled. "Same faces." Your aunt told him that it was the sea air.','You and Toste stood by the water one evening and looked at your faces in it, side by side, as one does on the first day of a new year. Nothing had moved. "Good evening," said Toste to the one in the water. "Are you still here?" "Yes," you said, "and so am I."'];
