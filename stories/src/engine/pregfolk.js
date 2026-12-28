/* ---- the hero's own pregnancy told for each folk (Mawk 28.12). Texts: pregfolk_src.py -> pregfolk.json.
   Dreams in month 3 and 8, a kick in month 5, less room in month 7, a birth, and the first days with the child. ---- */
const PF=@@PREGFOLKDATA@@;let PASSING=false;
/* one of the two texts, never the same for two children in a row. Some need summer, the first kick, or a certain aunt */
const pfText=(key,i,o)=>{const d=PF[(FOLK.find(f=>f[0]===H.folk)||[])[1]];if(!d)return'';const L=d[key].filter(e=>!(e.flag&&!flags.has(e.flag))&&!(e.nowinter&&seasonOf()==='winter')&&!(e.first&&o.kicked)),e=L.includes(d[key][i%2])?d[key][i%2]:L[0];return e.t.replace(/\{o\}/g,o.n||'').replace(/\{child\}/g,o.child||'')};
const pfNo=x=>(W.kids||[]).length+Math.max(0,pregs().findIndex(y=>y.by===x.by)),
 pfDream=(x,n2)=>pfText(carrier(x)?'carry_dream':'father_dream',pfNo(x)+n2,{n:first(x.by)}),
 pfKick=x=>pfText('carry_kick',pfNo(x),{kicked:x.s&&x.s.kick_});
/* a small scene in the morning. When time passes quickly it is told in the summary instead */
function folkPreg(x,p,au,m){if(PASSING||!x.told||m<2||m>8)return null;const s=x.s,n=first(x.by),me=carrier(x),once=k=>!s[k]&&(s[k]=W.day);
 if(m<5&&once('fd')||m===8&&once('fd2')){const two=m===8;return mk('fdream_'+x.by,two?'One More Dream':'Somebody in Your Dream',[p,au],pfDream(x,two?1:0),[
  ch(`Tell ${n} about it`,two?`${n} has had a dream as well, but in that one the child was a very polite goat. You agree that your dream is the better one. {partner.He} asks you to tell it once more, more slowly this time.`:`${n} wants to hear all of it, and then all of it again. "What did the voice sound like?" {partner.he} asks. "Was it happy?" You say that it was. {partner.He} goes around smiling to {partner.himself} for the rest of the day.`,{people:[{id:x.by,bond:5}],xp:10}),
  ch('Ask your aunt what it means',two?`"It means that it will not be long," says Bergny. "People always dream more towards the end. I would not call it magic. It is hard to sleep well when somebody is waiting." She goes to count the clean cloths once more.`:`Bergny listens with her head on one side. "Some say that dreams like that come from the dísir," she says. "The mothers of the family, who look after us." She stirs the porridge for a while. "I think that my sister would have wanted to say hello."`,{people:[{id:'bergny',bond:5}],xp:10}),
  ch('Keep it to yourself, and close your eyes again',`You try to get back into the dream. It does not work, but you remember it, every little thing. You decide that you will tell it to the child one day.`,{xp:15},'exp')],{pic:'p1_1',fx:'fire',day:false})}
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
/* the birth of a child outside the big scene with the husband or wife */
const folkBirth=x=>pfText(carrier(x)?'carry_birth':'father_birth',pfNo(x),{n:first(x.by)});
/* a child of the hero's own blood shows what it has from the family */
const ownBlood=k=>!!k.by&&(person(k.by).gender==='woman')!==heroW(),
 newKid=k=>ownBlood(k)&&!k.fs&&k.day!=null&&W.day-k.day>=8&&W.day-k.day<200&&!gone(k),
 kidFirst=(k,i)=>pfText('child_first',i,{child:k.name});
function firstDays(){if(PASSING)return null;const i=(W.kids||[]).findIndex(newKid);if(i<0)return null;const k=W.kids[i],n=first(k.by),p={...person(k.by),id:'partner',real:k.by,name:n,img:pimg(k.by),fixed:1};
 return{...mk('ffirst_'+i,`The First Days with ${k.name}`,[p,person('bergny')],kidFirst(k,i),[
  ch(`Tell ${n} what you have seen`,`${n} does not believe you at first. Then you both sit beside ${k.name} for half the evening, and wait for it to happen again. It does not. "Tomorrow," says ${n}. {partner.He} does not look sorry at all to have to come back and try once more.`,{people:[{id:k.by,bond:6}],xp:15}),
  ch('Ask your aunt if you were like that',`"You were much worse," says Bergny at once. Then she tells you about it, and she has forgotten nothing. It takes a long time, and ${k.name} falls asleep in her lap in the middle of it.`,{people:[{id:'bergny',bond:6}],xp:15}),
  ch(`Stay a little longer with ${k.name}`,`There is water to carry, and wood to chop. It can wait. ${k.name} takes hold of your finger and falls asleep, and you do not dare to move until it is almost dark.`,{xp:20},'do')],{pic:'p1_1',fx:'fire'}),now:()=>{k.fs=W.day}}}
/* for the summary after "Let time pass": the first of these that the player has not seen */
function pregNote(x){if(!x.told)return'';const s=x.s||(x.s={}),m=mon(x),me=carrier(x),t=m<2||m>8?'':me&&m>=7?(s.fb?'':(s.fb=W.day,pfText('carry_belly',pfNo(x),{}))):me&&m>=5?(s.fk?'':(s.fk=W.day,pfKick(x))):s.fd?'':(s.fd=W.day,pfDream(x,0));return t?'\n\n'+t:''}
