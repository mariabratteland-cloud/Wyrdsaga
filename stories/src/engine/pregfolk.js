/* ---- the hero's own pregnancy told for each folk (Mawk 28.12). Texts: pregfolk_src.py -> pregfolk.json.
   Dreams in month 3 and 8, a kick in month 5, less room in month 7, a birth, and the first days with the child. ---- */
const PF=@@PREGFOLKDATA@@;let PASSING=false;
/* one of the two texts, never the same for two children in a row. Some need summer, the first kick, or a certain aunt */
const pfText=(key,i,o)=>{const d=PF[(FOLK.find(f=>f[0]===H.folk)||[])[1]];if(!d)return'';const L=d[key].filter(e=>!(e.flag&&!flags.has(e.flag))&&!(e.nowinter&&seasonOf()==='winter')&&!(e.first&&o.kicked)),e=L.includes(d[key][i%2])?d[key][i%2]:L[0];return e.t.replace(/\{o\}/g,o.n||'').replace(/\{child\}/g,o.child||'')};
const pfNo=x=>(W.kids||[]).length+Math.max(0,pregs().findIndex(y=>y.by===x.by)),
 pfDream=(x,n2)=>pfText(carrier(x)?'carry_dream':'father_dream',pfNo(x)+n2,{n:first(x.by)}),
 pfKick=x=>pfText('carry_kick',pfNo(x),{kicked:x.s&&x.s.kick_});
/* a small scene in the morning. When more than a year passes it is told in the summary instead */
function folkPreg(x,p,au,m){if(PASSING||!x.told||m<2||m>8)return null;const s=x.s,n=first(x.by),me=carrier(x),once=k=>!s[k]&&(s[k]=W.day);
 if(m<5&&once('fd')||m===8&&once('fd2')){const two=m===8;return mk('fdream_'+x.by,two?'One More Dream':'Somebody in Your Dream',[p,au],pfDream(x,two?1:0),[
  ch(`Tell ${n} about it`,two?`${n} has had a dream as well, but in that one the child was a very polite goat. You agree that your dream is the better one. {partner.He} asks you to tell it once more, more slowly this time.`:`${n} wants to hear all of it, and then all of it again. "What did the voice sound like?" {partner.he} asks. "Was it happy?" You say that it was. {partner.He} goes around smiling to {partner.himself} for the rest of the day.`,{people:[{id:x.by,bond:5}],xp:10}),
  ch('Ask your aunt what it means',two?`"It means that it will not be long," says Bergny. "People always dream more towards the end. I would not call it magic. It is hard to sleep well when somebody is waiting." She goes to count the clean cloths once more.`:`Bergny listens with her head on one side. "Some say that dreams like that come from the dísir," she says. "The mothers of the family, who look after us." She stirs the porridge for a while. "I think that my sister would have wanted to say hello."`,{people:[{id:'bergny',bond:5}],xp:10}),
  ch('Keep it to yourself, and close your eyes again',`You try to get back into the dream. It does not work, but you remember it, every little thing. You decide that you will tell it to the child one day.`,{xp:15},'exp')],{pic:'p1_1',fx:'fire',day:false})}
 if(m===8&&s.fd2&&W.day>s.fd2+4&&ownT(x.by,'heavy',0)&&once('fh'))return agMid('heavy',x)||HEAVY(x,p,au);
 if(!me)return null;
 if(m===5&&s.belly&&W.day>s.belly+4&&once('fk'))return mk('fkick_'+x.by,'A Small Foot',[p,au],pfKick(x),[
  ch('Tap back, twice, with one finger',`You tap twice, and wait. For a while nothing happens. Then you feel two small taps from the inside, right under your finger. It could be chance. You decide that it is not.`,{xp:15},'do'),
  ch(`Find ${n}, and tell {partner.him} at once`,`${n} wants to know exactly where it was, and how hard, and if it was a hand or a foot. "A foot," you say. {partner.He} looks as proud as if {partner.he} had kicked somebody {partner.himself}.`,{people:[{id:x.by,bond:6}],xp:10}),
  ch('Tell your aunt that the child is strong',`"Of course it is strong," says Bergny. "It is one of ours." But a little later you see that she has put the good bowls on a higher shelf.`,{people:[{id:'bergny',bond:5}],xp:10})]);
 if(m===7&&once('fb'))return mk('fbelly_'+x.by,'A Little Less Room',[p,au],pfText('carry_belly',pfNo(x),{})+`\n\nYou are heavy now, and slow. Everything that takes strength or speed is harder until the child is born.`,[
  ch(`Let ${n} carry things for you today`,`${n} carries the water, the wood and the basket. When {partner.he} tries to carry your spoon as well, you take it back. "I can still do THIS," you say.`,{people:[{id:x.by,bond:6}],xp:10}),
  ch('Sit down, and put your feet up',`You put your feet on a stool, and look at them. You have not seen them for a while. The child moves around a little, and then lies still as well. It is a good hour.`,{xp:15},'do'),
  ch('Ask your aunt if it is supposed to be like this',`"Exactly like this," says Bergny. She puts a rolled blanket behind your back, a little lower than you would have done, and at once it stops hurting. "I have learned that from Oddveig," she says. "Do not tell her that it works."`,{people:[{id:'bergny',bond:6}],xp:10})]);
 return null}
/* Toste brings the cradle when the child came before the cradle scene (ho_toste_wish), also when the two are not married or have not spoken of it (Mawk 29.12) */
function tosteCradle(x,p,au){if(x.by!=='toste'||!carrier(x)||!x.told||W.day<x.told+3||mon(x)>8||flags.has('ho_cradle')||W.did.ho_toste_wish!=null||tosteAway()||apart('toste')||(taken()&&taken()!=='toste')||(W.kids||[]).some(k=>k.by==='toste'))return null;
 const wed=W.spouse==='toste',soon=!wed&&(flags.has('ta_engaged')||flags.has('ho_engaged'));
 const order=wed?'':soon?`\n\nHe pushes a wood chip away with his foot. "I had thought that I would be married before I had a child," he says. "That is the order in all the songs. First the wedding, and then the cradle." He scratches his beard. "I have not even got a clean shirt for the wedding yet, and here I stand with a cradle."\n\n"Are you sorry about it?" you ask.\n\n"Sorry?" says Toste. "I am so glad that I have not slept since you told me. Somebody will just have to change the songs."`
  :`\n\nHe pushes a wood chip away with his foot. "I had thought that I would be married before I had a child," he says. "That is the order in all the songs. First the wedding, and then the cradle." He looks at you quickly. "I am not saying it to make you hurry. I only noticed it, in the middle of the goat."\n\n"Are you sorry about it?" you ask.\n\n"Sorry?" says Toste. "I am so glad that I have not slept since you told me. Somebody will just have to change the songs."`;
 const to=(c,n)=>{c.win.next=n;return c},F={flags:['ho_cradle']};
 const s=mk('toste_cradle','What Toste Has Been Carving',[p,au],`When you come in this morning, Toste is standing in the middle of the floor with both hands behind his back. There are wood chips in his beard.

"It is a bread trough," he says, before you have asked about anything.

It is not a bread trough. It is too long for that, and it rocks. He sees that you see it. Slowly he puts it down on the floor between you. It is a cradle of light birch wood. Along the edge he has carved a row of small animals, and all of them are holding hands. One of them is a goat.

"I started on it the same night that you told me," he says. "I have never wanted this before. I did not think that it was for me. I have walked past so many houses with a light in the window and children who laugh, and I have always walked on." He looks down at his hands. "And then you came. It is not that I wanted just any child. It is you. I love you so much that there is not room for all of it in the two of us. And now there is going to be somebody who is a little bit of you and a little bit of me. With your eyes and, if we are lucky, somebody else's nose."`+order+`

He gives the cradle a small push with his foot. It rocks without a sound. "It can also hold bread," he says. "Until it is needed."`,[
  to(ch('Step over the cradle, and put your arms around him',`You step over the cradle and hold him as tightly as you can. He makes a sound that is not a word. Then he lifts you up to spin you around, remembers in the middle of it, and puts you down again as if you were made of eggs.

"Was that all right?" he asks, quite pale. "Are you both all right?" You say that you both are. He takes a step back to look at you, and hits his head on the beam so hard that all the pots jump. "That did not hurt," he says, with tears in his eyes. He is laughing.`,{...F,people:[{id:'toste',bond:20}],xp:20},'do'),'night'),
  to(ch('Ask him what he is afraid of',`He sits down on the edge of the table. "That I shall be bad at it," he says. "That it will have my nose." He tries to smile, but it does not work. "And that I shall love it so much that I will not know where to put it. I have lost people. You do not get better at that by practising."

You sit down beside him, close, and put your hand in his. After a while he squeezes it. "But I would rather be afraid together with you two than be brave alone," he says quietly. "I noticed that while I was carving the goat."`,{...F,people:[{id:'toste',bond:22}],xp:25},'exp'),'night'),
  ...(wed?[]:[to(ch(soon?'Say that the child can dance at the wedding':'Say that the three of you can take things in your own order',soon?`"Then there will be three of us at the wedding," you say. "One way or another."

Toste thinks about it. A smile spreads slowly over his whole face. "I shall have to make a very small bench," he says. He has already got his knife out. You take it from him, and give him a piece of bread instead.`:`"We can take it in our own order," you say. "The child first. Then breakfast. Then we will see."

He laughs, and you can see his shoulders come down. "Breakfast is a good thing to have in the middle," says Toste. He takes your hand and holds it against his cheek. "I am not going anywhere, whatever order it comes in. I wanted you to know that. That is really what the cradle says. The goat is only there to be nice to look at."`,{...F,people:[{id:'toste',bond:20}],xp:20}),'night')])],{fx:'fire'});
 s.steps.night={pic:'p1_1',day:false,fx:'fire',text:`That evening your aunt suddenly remembers that she has to sleep over at Oddveig's. She says so very loudly, and she takes both the goat and the frying pan with her. The door shuts. It becomes quiet.

Toste puts more wood on the fire, although it does not need any. He moves the cradle a little closer to the warmth. He moves it back again. "I have stood in front of two hundred people with a wooden hand on a stick," he says, "and I have never been as nervous as this. And it has not even come yet."

He sits down beside you. His eyes are grey-green in the daytime, but the firelight makes them light brown. He holds his hand out over your belly, and stops. "May I?" he asks.`,choices:[
  ch('Take his hand, and put it there',`You put his hand where it is supposed to be. His palm is rough and very warm. He sits so still that you can hear the fire breathe.

"Hello," he whispers at last. "I am the one with the nose." He is quiet for a while. "I have made you a goat," he says. Then he has to stop, because his voice does not hold any longer.`,{people:[{id:'toste',bond:15}],xp:15},'do'),
  ch('Ask him to sing for the two of you',`He sings so softly that you feel it more than you hear it, through his chest and into your back. He has made the song himself. It is about a light in a window, and somebody who does not walk on this time.

"There is a verse missing," you say when it is over. "Yes," says Toste. "I am waiting to find out what the name is."`,{people:[{id:'toste',bond:15}],xp:15}),
  ch('Lean against him, and close your eyes',`You lean against him with your nose against his neck. He smells of wood and smoke. "This is a very good evening," he says. He pulls the blanket up around you, and tucks it in at the back, where you always get cold.

You are nearly asleep when you hear him whisper something. He is not talking to you. He is talking to the cradle. "There is no hurry," he tells it. "But somebody is on the way."`,{people:[{id:'toste',bond:15}],xp:15},'do')]};
 return s}
/* the birth of a child outside the big scene with the husband or wife */
const folkBirth=x=>{const i=pfNo(x),o=ownT(x.by,'birth',i>>1);return o&&(i?i%2===0:x.day%2===0)?o:pfText(carrier(x)?'carry_birth':'father_birth',o&&i?i>>1:i||x.day>>1,{n:first(x.by)})};
/* ---- the other parent's own words, for those who have them (life/*.json from ChatGPT) ---- */
const ownT=(id,key,i,k)=>{const L=(LF.own[id]||{})[key];return L&&L.length?lwords(L[i%L.length],id,null,k):''},ownL=(id,key)=>((LF.own[id]||{})[key]||[]).map(t=>lwords(t,id,null));
/* he hears that he is going to be a father. Toste's answer about a child of their own blood always comes when the two have wished for one */
const hisAnswer=id=>{const N=HP.town.news[id],L=[N,...ownL(id,'told_glad'),...ownL(id,'told_afraid')].filter(Boolean);return id==='toste'&&flags.has('ho_want_child')&&!(W.kids||[]).length?N:pick('ans'+id,L)};
/* '' = the older words, which only Ylva and Alva have */
const herNews=id=>{const L=ownL(id,'tells_you');return L.length?pick('new'+id,id==='ylva'||id==='alva'?['',...L]:L):''};
const herSign=id=>{const L=ownL(id,'sign');return L.length?pick('sgn'+id,CR[id]?L:['',...L]):''};
const askDenies=id=>{const L=ownL(id,'denies');return L.length?[ch('Ask her quietly if she is going to have a child',pick('den'+id,L),{people:[{id,bond:1}],xp:5})]:[]};
function heGuesses(x,p){const id=x.by,G=ownL(id,'guesses');if(!G.length)return null;const t=pick('gs'+id,CR[id]?G:['',...G]);if(!t)return null;
 return mk('dad_sees','He Has Noticed Something',[p],t,[{t:'Tell him that you are going to have a child, and that it is his',k:'talk',go:()=>tellHim(x)},ch('Say that you will tell him something soon',`"Soon?" says ${first(id)}. "Good soon, or bad soon?" "Good soon," you say. He nods, and tries not to ask any more. He almost manages it for a whole evening.`,{people:[{id,bond:4}]})])}
/* a child is a few weeks old, and the other parent is busy with it */
const laterKid=k=>ownBlood(k)&&!k.fa&&k.day!=null&&W.day-k.day>=35&&W.day-k.day<330&&!gone(k)&&!!ownT(k.by,'after',0,k);
function weeksLater(){const i=(W.kids||[]).findIndex(laterKid);if(i<0)return null;const k=W.kids[i],n=first(k.by),p={...person(k.by),id:'partner',real:k.by,name:n,img:pimg(k.by),fixed:1};
 return{...mk('fafter_'+i,`${n} and ${k.name}`,[p,person('bergny')],ownT(k.by,'after',i,k),[
  ch(`Sit down with them for a while`,`You sit down close to them. Nobody says anything clever. ${k.name} yawns, and then ${n} yawns, and then you do. It is the best hour of the whole week.`,{people:[{id:k.by,bond:6}],xp:15},'do'),
  ch(`Take ${k.name}, and let ${n} rest`,`${n} says that it is not needed. Then {partner.he} sits down, only for a moment, and is asleep at once. You walk up and down with ${k.name}, and tell the child very quietly who is snoring.`,{people:[{id:k.by,bond:8}],xp:10},'do')],{pic:'p1_1'}),now:()=>{k.fa=W.day}}}
/* the last weeks */
const HEAVY=(x,p,au)=>{const n=first(x.by),me=carrier(x);return mk('fheavy_'+x.by,'Not Long Now',[p,au],ownT(x.by,'heavy',pfNo(x)),me?[
  ch(`Lean on ${n}`,`You lean on him with your whole weight, and he stands quite still, as if somebody had given him something very fine to hold. "Better?" he asks. "Better," you say.`,{people:[{id:x.by,bond:6}],xp:10},'do'),
  ch('Tell him that you are tired of being pregnant',`"I know," says ${n}. He does not say that it will soon be over, and he does not say that it is worth it. He goes and finds you something to eat. It is exactly the right answer.`,{people:[{id:x.by,bond:7}],xp:10})]:[
  ch('Help her, and do not talk about it',`You do what has to be done, and talk about something else. After a while ${n} puts her hand on your arm. "Thank you," she says. "For not saying anything about my feet."`,{people:[{id:x.by,bond:6}],xp:10},'do'),
  ch('Ask what she would like most of all',`"To sleep on my stomach," says ${n} at once. You cannot help her with that. But you find two more pillows, and in the evening you build something out of them that almost feels the same.`,{people:[{id:x.by,bond:7}],xp:10})])};
/* a child of the hero's own blood shows what it has from the family */
const ownBlood=k=>!!k.by&&(person(k.by).gender==='woman')!==heroW(),
 newKid=k=>ownBlood(k)&&!k.fs&&k.day!=null&&W.day-k.day>=8&&W.day-k.day<200&&!gone(k),
 kidFirst=(k,i)=>[pfText('child_first',i,{child:k.name}),hairLine(k)].filter(Boolean).join('\n\n');
function firstDays(){if(PASSING)return null;const ag=agAfter();if(ag)return ag;const i=(W.kids||[]).findIndex(newKid);if(i<0)return weeksLater();const k=W.kids[i],n=first(k.by),p={...person(k.by),id:'partner',real:k.by,name:n,img:pimg(k.by),fixed:1};
 return{...mk('ffirst_'+i,`The First Days with ${k.name}`,[p,person('bergny')],kidFirst(k,i),[
  ch(`Tell ${n} what you have seen`,`${n} does not believe you at first. Then you both sit beside ${k.name} for half the evening, and wait for it to happen again. It does not. "Tomorrow," says ${n}. {partner.He} does not look sorry at all to have to come back and try once more.`,{people:[{id:k.by,bond:6}],xp:15}),
  ch('Ask your aunt if you were like that',`"You were much worse," says Bergny at once. Then she tells you about it, and she has forgotten nothing. It takes a long time, and ${k.name} falls asleep in her lap in the middle of it.`,{people:[{id:'bergny',bond:6}],xp:15}),
  ch(`Stay a little longer with ${k.name}`,`There is water to carry, and wood to chop. It can wait. ${k.name} takes hold of your finger and falls asleep, and you do not dare to move until it is almost dark.`,{xp:20},'do')],{pic:'p1_1',fx:'fire'}),now:()=>{k.fs=W.day}}}
/* for the summary after "Let time pass": the first of these that the player has not seen */
function pregNote(x){if(!x.told||!PASSING)return'';const s=x.s||(x.s={}),m=mon(x),me=carrier(x),t=m<2||m>8?'':me&&m>=7?(s.fb?'':(s.fb=W.day,pfText('carry_belly',pfNo(x),{}))):me&&m>=5?(s.fk?'':(s.fk=W.day,pfKick(x))):s.fd?'':(s.fd=W.day,pfDream(x,0));return t?'\n\n'+t:''}
/* wise women help a hero who is carrying a child: one piece of advice at a time, each once in every pregnancy (texts: "helps" in dialogN) */
function helpAsk(id){const x=pregs().find(x=>carrier(x)&&x.know),h=(LF.own[id]||{}).helps;if(!x||!h)return[];const i=h.map((t,i)=>i).filter(i=>h[i].m<=mon(x)&&!W.heard.includes('help_'+id+i+'_'+x.day)).sort((a,b)=>h[b].m-h[a].m)[0];return i==null?[]:[{t:words('Ask {p.him} for advice about the baby',id),k:'talk',tid:'help_'+id+i+'_'+x.day,win:{text:h[i].text,effects:{people:[{id,bond:3}]},next:'more'}}]}
