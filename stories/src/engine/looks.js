/* what the hero sees of the others (Mawk 31.12). Nobody tells the hero about a night, and only a close friend tells about love: the hero sees a warm look, is asked to a wedding, and one day there is a cradle by the door.
   {n} is the one the hero has come to see, {o} the other one. Words like {p.he} {o.he} {k.he} as in lives.js */
const LOOK={
glance:[`You are talking to {n} about nothing in particular when {o} walks by with a basket. {o.He} doesn't stop. But {o.he} looks over {o.his} shoulder, and {n} looks back, and it lasts one breath longer than it needs to.

"Where were we?" asks {n}. {p.His} ears are red.`,
`{o} is on the other side of the square, busy with a rope. {n} is on this side, busy with you. Neither of them is getting much done. Every time one looks up, the other has just looked down.

"Is the sun strong today?" you ask. "Very," says {n}. It is raining a little.`,
`{n} is wearing a cloak that you have seen before. It took you a moment to remember where. It was on {o}, yesterday.

{p.He} sees you look at it and pulls it a little closer. "It was a cold morning," {p.he} says. That is all {p.he} says. But when {o} goes past in only a tunic, shivering, all three of you look at the sky.`,
`{o} comes over to borrow a needle. {n} finds one at once. {o} says thank you. {n} says that it was nothing. Then they stand there, both holding on to the same needle.

A dog barks. {o} leaves with long steps and without the needle. "{o.He} will be back for it," says {n}, and puts it where it is easy to find.`],
in_love:[`{n} answers everything you say, but {p.his} eyes are somewhere else. You turn round to see what is so interesting. It is {o}, who is stacking wood. {o.He} is not even doing it well.

"What did you say?" asks {n}. You haven't said anything for a while.`,
`{n} is combing {p.his} hair with {p.his} fingers when you come. It looked better before. "Has {o} been here today?" {p.he} asks, as if it was a question about the weather.

You say that you haven't seen {o.him}. "No," says {n}. "Not that I was wondering." {p.He} goes on combing.`,
`{o} drops a spoon on the other side of the well, and {n} is there to pick it up before it has stopped ringing. You didn't know that {p.he} could move so fast.

{o} says thank you and walks on. {n} stands there with an empty hand and a very happy face. "It was only a spoon," {p.he} tells you.`],
courting:[`You find {n} by following the laughter. {p.He} is sitting on a wall with {o}, close together, although it is a long wall. They share one apple. {o} takes a bite and hands it back without looking, as people do who have done it many times.

When {n} sees you, {p.he} moves over to make room. {p.He} doesn't let go of {o.his} hand.`,
`There is a wreath of flowers on {n}'s head. It is crooked, and there are more leaves than flowers in it. "{o} made it," {p.he} says, and dares you with {p.his} eyes to say something about it.

A little farther away {o} is wearing one just like it. {o.His} has a beetle in it. Neither of them seems to mind.`,
`{n} and {o} are carrying a bench across the yard. It's a small bench, and one of them could have done it alone. They have stopped in the middle to look at each other. A hen has jumped up and sat down on it.

You clear your throat. They put the bench down at once, both red in the face, and the hen complains.`],
wed:[`{n} is polishing something on {p.his} sleeve. It is a silver ring, quite new, and it is sitting on {p.his} finger. {o} walks past with a bucket, and there is one on {o.his} hand as well.

"The bridal ale was only small," says {n}. "There's a piece of the honey cake left." You get it. It's hard as a stone, and you eat all of it.`,
`The door that used to have one pair of shoes outside it has two now. {o} comes out in {o.his} socks, takes the wrong pair, and goes to fetch water in shoes that belong to {n}.

{n} watches it from the bench beside you. There's a ring on {p.his} finger. "Every single morning," {p.he} says, and doesn't sound sorry at all.`],
quarrel:[`{n} is chopping wood. There is already enough of it for two winters. On the other side of the fence {o} is hammering on something that isn't broken.

"Is everything well?" you ask. "Yes," says {n}, and splits a log so hard that one half lands in the neighbour's soup. The hammering stops for a moment. Then it goes on, louder.`,
`{o} comes round the corner, sees {n}, and turns on {o.his} heel. {n} has suddenly found something very interesting at the bottom of an empty barrel.

"What's in there?" you ask. "Nothing," says {p.his} voice from inside. "I'm looking at it."`],
over:[`{n} is sitting on the long wall, all alone. There is an apple beside {p.him}, and nobody has taken a bite of it. {o} goes past down by the water, on the other path.

You don't ask. After a while {n} holds the apple out to you. "Take it," {p.he} says. "It's a good apple. I'm just not hungry."`,
`There is a wreath hanging on a nail by {n}'s door, brown and dry. {p.He} sees you looking at it. {p.He} takes it down, holds it over the fire, and hangs it up again.

"Tomorrow," {p.he} says. Outside {o} is walking by. {o.He} looks at the door, and then at the ground.`],
newborn:[`There is a cradle outside {n}'s door that was not there the last time. You bend down. Somebody very small is lying in it and looks at you with great distrust.

"That's {child}," says a tired voice. {n} is sitting behind the door with {p.his} back against the wall. {o} is asleep on {p.his} shoulder with {o.his} mouth open. "Whisper," says {n}. "Please. Whisper."`,
`{n} comes towards you with {p.his} cloak buttoned up in a strange way. The cloak sneezes. {p.He} opens it a little, and there is a tiny face with a lot of forehead.

"{child}," {p.he} says, and nothing more, because {p.his} voice won't do it. Behind {p.him} comes {o} with four blankets, a goat and a look of great worry.`.replace('buttoned up','pinned together'),
`You hear {n} before you see {p.him}. {p.He} is singing, and it isn't a good song. It has only one word in it, and the word is {child}.

A small fist sticks up from the bundle on {p.his} arm. {o} walks beside them and holds a hand under {p.his} elbow, although {n} hasn't dropped anybody yet. "Do you want to say good day?" asks {n}. The fist gets hold of your nose.`],
grown:[`A child you don't know is standing in front of you with a stick. "Who goes there?" it says. "I live here," you say. The child thinks about it.

"{child}! Let people through!" shouts {n}. You look at {n}, and at {o} behind {p.him}, and at the child, who has {p.his} chin and {o.his} way of standing. How long is it since you were here?

"Already {age}," says {n}, and sighs.`,
`Somebody small runs into your legs, bounces, and sits down on the ground. "That one is ours," says {n}. {p.He} lifts the child up by the belt, as if it was a bucket. "This is {child}. {k.He} is {age}, and never looks where {k.he} is going. {k.He} has that from {o}."

"I heard that!" shouts {o} from inside.`]};
const LOOKSAY={
warm:[['Say nothing, and smile a little',`You look at your own feet, and smile at them. {n} sees it. "What?" {p.he} says. "Nothing," you say. "I have nice feet."

{p.He} laughs, and {p.his} shoulders come down. You talk about fish for a while, and both of you are very pleased with the fish.`],['Nod towards {o}, and ask if {p.he} has something to do',`"I don't want to keep you," you say, and nod across the square. {n} looks where you are looking. "I only have to..." {p.he} says, and can't find anything that {p.he} has to do. {p.He} goes all the same.

After a few steps {p.he} turns round and gives you a grateful look.`]],
sad:[['Sit down beside {p.him} for a while',`You sit down and look the same way as {n} does. You don't ask, and {p.he} doesn't say. A gull walks past, very busy.

"Thank you," says {n} after a while. "Everybody else had advice."`],['Talk about something quite different',`You tell {p.him} about the goat that got onto the roof and wouldn't come down before somebody had sung to it. {n} tries not to listen. "Which song?" {p.he} asks in the end.`]],
wed:[['Wish the two of them many good years',`"Many good years," you say, "and a dry roof." {n} says it once more under {p.his} breath, as if to try how it feels. "The roof leaks already," {p.he} says. "But the years are going well so far. All nine days of them."`],['Ask who cried the most',`"{o}," says {n} at once. "{n}!" shouts {o} from somewhere behind the house. They go on about it for quite some time. In the end they agree that it was the cook.`]],
kid:[['Wish the child a long life and dry feet',`"A long life, good friends and dry feet," you say. It's an old wish, and a good one. {child} yawns at it. {n} doesn't. {p.He} says it again, very quietly, to remember it.`],['Offer to hold {child} while {p.he} eats something',`{n} looks at you, and then at {p.his} bread, which has a bite in it from this morning. {p.He} hands you {child}. You walk up and down. When you turn round, {n} has fallen asleep with the bread in {p.his} hand.`]]};
const LOOKKIND={glance:'warm',in_love:'warm',courting:'warm',wed:'wed',quarrel:'sad',over:'sad',newborn:'kid',grown:'kid'};
/* only somebody who really knows the hero tells it: a companion, or a bond of 60 */
const confides=id=>comp()===id||(W.bond[id]||0)>=60||W.spouse===id;
/* what the hero can answer to the looks from part 6: two pairs for every kind, by turns */
const SEENSAY={
warm:[[['Say nothing, and raise your eyebrows',`You say nothing. You only look at {n} with your eyebrows a little higher than usual. "Don't," says {n}, and begins to laugh.`],['Say that {o} is good company',`"Do you think so?" asks {n}, much too fast. You say that you do. {n} nods for quite some time. "So do I," {p.he} says. "Since you ask."

You hadn't asked.`]],[['Hum a bit of an old love song',`You hum it very quietly, and look at something else. "That isn't funny," says {n}. A little later {p.he} is humming it too.`],['Ask how {p.he} is today',`"Very well," says {n}. "Very, very well." {p.He} listens to {p.his} own words, and looks a little surprised. "Better than yesterday. And yesterday was good."`]]],
courting:[[['Say that they look happy together',`"Do we?" says {n}, as if you had given {p.him} a present. {p.He} thinks about it all the time you are talking about other things. "We do, don't we?" {p.he} says in the end.`],['Close your eyes, and count to twenty',`You close your eyes and count slowly. It becomes very quiet. At nineteen {n} says, "You can look now." {p.His} cheeks are pink.`]],[['Tease {p.him} a little',`You say that you remember when {n} could talk about something other than {o}. "When was that?" {p.he} asks. You both try to remember. In the end you agree that it must have been before the herring came.`],['Ask what {p.he} likes best about {o}',`"That's easy," says {n}, and opens {p.his} mouth. Then {p.he} closes it again. "It isn't easy," {p.he} says. "There are too many things standing in the door at the same time."`]]],
wed:[[['Wish the two of them many good years',`"Thank you," says {n}. "{o} wants forty. I said fifty, and now we can't agree." {p.He} doesn't look as if {p.he} minds.`],['Ask what it is like to be married',`{n} thinks it over. "It's the same as before," {p.he} says. "But now somebody asks where I've been, and really wants to know."`]],[['Wish them bread, peace and warm feet',`"Bread on the table, peace in the house and warm feet," you say. "Two out of three," says {n}. "Have you ever felt {o}'s feet?"`],['Ask if {p.he} has learnt anything new about {o}',`"{o} talks in {o.his} sleep," says {n}. "Last night it was about turnips." You ask what {o.he} said about them. "That they were coming," says {n}.`]]],
quarrel:[[['Ask if {p.he} wants to talk about it',`"No," says {n}. Then {p.he} talks about it until your feet are asleep. When {p.he} has finished, {p.he} looks lighter. "I may have been a little bit wrong," {p.he} says. "Don't tell {o}. I'll do it myself."`],['Talk about something quite different',`You tell {p.him} about a hen that has fallen in love with your left shoe. {n} keeps a straight face as far as the part where you gave it the shoe. Then it's all over.`]],[['Ask what it is about',`"Nothing," says {n}. "That's the worst kind. You can't even say sorry for it." You say that it may be worth a try. {n} looks at {p.his} hands and thinks about it.`],['Ask {p.him} to show you a good knot',`{n} knows a great many knots. By the third one {p.his} voice has become soft again, and {p.he} sighs. "{o} taught me that one," {p.he} says.`]]],
over:[[['Stay with {p.him} for a while',`You stay. You don't say anything wise, because you can't think of anything. After a while {n} leans {p.his} shoulder against yours. "That's better than what the others said," {p.he} tells you.`],['Ask {p.him} to come and eat with you one evening',`"Is it your aunt who cooks?" asks {n}. You say that it is. "Then I'll come," {p.he} says. It's almost a smile.`]],[['Let {p.him} talk, and only listen',`{n} talks a little about {o}, and then a little about the weather, and then about supper. "I think I could eat something," {p.he} says, and sounds surprised.`],['Say that it will hurt less one day',`"Which day?" asks {n}. You say that you don't know. {p.He} nods slowly. "At least you're honest," {p.he} says. "Everybody else keeps saying tomorrow."`]]],
made_up:[[['Say that you are glad for them',`"So am I," says {n}. "After two days I had nothing left to be angry about, and had to use old things."`],['Ask who said sorry first',`"I did," says {n}. A moment later {p.he} adds, "At the same time as {o}. But I was louder."`]],[['Say that it was about time',`"We're both bad at being angry," says {n}. "{o} forgets what it was about, and I get hungry."`],['Ask who was right',`{n} opens {p.his} mouth, and you can see that {p.he} has the answer ready. Then {p.he} closes it again. "The goat," {p.he} says. "We've agreed that it was the goat."`]]],
belly:[[['Wish her and the little one well',`{n} puts her hand on her belly. "Did you hear that?" she says to it. She waits, with her head on one side. "No answer. Asleep, I think. It only wakes up when I lie down."`],['Carry something heavy for her',`You take the heaviest thing that {n} has with her, and she lets you. "I could do it myself," she says. You say that you know. "But I won't," says {n}, and swings her empty arms.`]],[['Ask how she is feeling',`"Hungry," says {n}. "Then tired. Then hungry again. And yesterday I cried because a duck looked at me." She smiles. "It was a very kind look."`],['Say that she looks well',`"Thank you," says {n}. "You're the first who hasn't told me what to eat." Then she looks at you with narrow eyes. "You aren't going to tell me what to eat, are you?"`]]],
newborn:[[['Wish the child a long life and warm feet',`"A long life and warm feet," you say. {child} answers with a hiccup. "That means thank you," says {n}. "Or more milk. We're still learning."`],['Ask if they get any sleep',`"Sleep," says {n}, as if you had mentioned an old friend who has moved away. "I remember sleep. It was very good."`]],[['Say good day, very quietly',`You say it as quietly as you can. {child} opens one eye, looks at you, and shuts it again. "That's more than I got this morning," says {n}.`],['Offer to hold {child} for a while',`{n} puts {child} in your arms, and shows you how to hold the head. For a while nothing happens, and it's lovely. Then something warm runs down your sleeve. "Yes," says {n}. "That happens too."`]]],
grown:[[['Greet {child} very politely',`You bow, and say that it's an honour. {child} looks at you for a long time, and then gives you a wet pebble. "That's a great gift," says {n}. "I was only allowed to look at it."`],['Say that {child} has grown',`"Every night," says {n}. "I put {k.him} to bed, and in the morning the sleeves are too short." {child} holds out both arms to show you.`]],[['Ask {child} how things are going',`{child} shows you one foot, and then the other one. You say that they are both very fine. "We've heard a lot about those feet lately," says {n}.`],['Ask who {k.he} takes after',`"{o}," says {n}. "When {k.he} is loud. When {k.he} is asleep, {k.he} takes after me." {child} is not asleep.`]]]};
SEENSAY.glance=SEENSAY.in_love=SEENSAY.warm;
/* one of a list that fits the season, the least used first. W.lku counts them */
function lookPick(key,L){const U=W.lku||(W.lku={}),s={spring:'p',summer:'s',autumn:'a',winter:'w'}[seasonOf()],I=L.map((e,i)=>i).filter(i=>(!L[i].s||L[i].s.includes(s))&&(!L[i].ok||L[i].ok())),low=Math.min(...I.map(i=>U[key+i]||0)),J=I.filter(i=>(U[key+i]||0)===low),i=J[Math.floor(Math.random()*J.length)];U[key+i]=low+1;return L[i]}
/* a newborn baby is new for two months, and the small ones of part 6 are one to three years old */
const lookPool=(t,k)=>[...(LOOK[t]||[]).map(x=>({t:x,old:1})),...(LOOKN[t]||[]).map(e=>({...e,ok:()=>!k||(t==='newborn'?W.day-k.day<=60:t!=='grown'||W.day-k.day>=YEAR&&W.day-k.day<4*YEAR)}))];
function seenAt(id,t,o,k){const e=lookPick('lk_'+t,lookPool(t,k)),S2=SEENSAY[t],n=(W.lku['say_'+t]=(W.lku['say_'+t]||0)+1),R=e.old&&LOOKKIND[t]?LOOKSAY[LOOKKIND[t]]:S2[n%2];return{o:e.x?null:o,seen:1,text:lwords(e.t,id,o,k),L:R.map(([a,b],i)=>lsay(a,b,{people:[{id,bond:3+i}]},id,o,k))}}
/* ---- a wedding in Alder Bay, and the hero is asked to come. At most one in 40 days, and in long years only friends ---- */
const INVITE=[`Somebody has hung a small bunch of heather on your door, tied with a red thread. {o} is standing on the path and pretends to have come about something else.

"It means that you are to come," says {o.he}. "On the last day of the week. {n} and I are going to drink our bridal ale. There will be benches." {o.He} thinks about it. "There will probably be benches."`,
`{n} and {o} come up to the farm together, in clean clothes, although it is an ordinary day. They stand side by side in the yard and both begin to talk. They stop. They both begin again.

"We're getting married," says {n} at last, very fast. "And we'd like you to be there," says {o}. Then they breathe out at the same time.`,
`A boy you don't know runs into the yard with his cap in his hand. He shuts his eyes and says it all in one breath: "{n} and {o} send you their greetings and they are going to be married and there is ale and you are to come and I get a honey cake if I remember all of it."

He opens one eye. "Did I remember all of it?"`];
const FEAST=[`The hall is so full that people are sitting on each other's knees. {n} and {o} are in the high seat, and they are holding hands under the table, where everybody can see it. They have made their promises over a ring, with half the village as witnesses, and the other half standing on tiptoe.

Now the bridal ale goes round. It comes to you. All of them are looking at you.`,
`It rains on the wedding, so everything has been moved into the biggest barn. The cows have been asked to leave. One of them has said no. {n} and {o} have said their words to each other in front of her, and she has not had any objections.

There is a smell of hay and roast lamb. Somebody has begun to stamp out a rhythm on the floor.`,
`They have put the tables out in the grass, in one long row, with every bowl that Alder Bay owns. {o} has spilled soup on {o.his} fine clothes before the promises were made. So {n} has spilled some on {p.his} as well, on purpose, so that they match.

"Eat!" shouts {n} to everybody. "And then we dance until somebody falls!"`];
function wedInvite(){if(!W||W.go&&W.go.f)return null;const L=lives(),q=PASSING;if(W.day-(W.did.wedinv==null?-999:W.did.wedinv)<(q?300:40))return null;
 const c=L.c.find(c=>c.s===3&&!c.inv&&!c.arc&&!c.god&&(c.k||0)<3&&W.day-c.d<45&&[c.a,c.b].some(id=>(W.bond[id]||0)>=(q?30:8)));if(!c)return null;
 const[id,o]=(W.bond[c.a]||0)>=(W.bond[c.b]||0)?[c.a,c.b]:[c.b,c.a],z=t=>lwords(t,id,o),both=b=>[{id,bond:b},{id:o,bond:b}],iv=lookPick('inv',[...INVITE.map(t=>({t})),...INVN]),fe=lookPick('fst',[...FEAST.map((t,i)=>({t,p:['p2_1','p1_3','p1_2'][i],d:i===2?1:0,s:i===2?'psa':''})),...FSTN]),C=(t,x,e,k,r,l)=>ch(z(t),z(x),e,k,r,l&&z(l));
 const go=(t,x,e,k)=>{const y=C(t,x,e,k);y.win.next='feast';return y};
 const s=mk('wedding_'+id,'A Bridal Ale',[person(id),person(o)],z(iv.t),[
  go('Promise to come, and look for clean clothes',`You find a shirt that is nearly clean. Your aunt says that it is nearly not. In the end you walk down to the feast smelling of soap, with your hair still wet.`,{}),
  go('Bring them a gift',H.silver>=5?`You buy two cups of turned birch from a trader, and carry them down to the feast in your sleeves. {n} drinks from {o}'s, and {o} drinks from {n}'s, and nobody can make them see that it is wrong.`:`You have no silver to spare, so you pick out the best firewood you have, and tie a ribbon round it. "It's dry!" says {o}, deeply moved.`,{people:both(4),...(H.silver>=5?{silver:-5}:{})},'do'),
  C('Say that you cannot come, and wish them well',`"Then we will save you a piece of the cake," says {n}. They keep their word. A few days later it is standing on your doorstep in a bowl with a lid on, and a stone on the lid, because of the fox.`,{people:both(1)})],{pic:'p1_2'});
 s.steps.feast={pic:fe.p,day:!!fe.d,...(/p2_1|p3_4/.test(fe.p)?{fx:'fire'}:{}),text:z(fe.t),choices:fe.r?fe.r.map(([a,b],i)=>C(a,b,{people:both(4+i),xp:15,...(i?{}:{renown:1})},'do')):[
  C('Drink to them, and say a few words',`You get up. "May you always be angry at different times," you say. It becomes quiet. Then an old couple at the end of the table begins to laugh, and they can't stop, and soon the whole feast is laughing with them. {n} makes you say it again, so that {p.he} can remember it.`,{people:both(5),renown:1,xp:15},'talk',{stat:'CHA',dc:11},`You get up. You had a sentence. It was a good one. "May you," you say, and then it is gone. "May you," you try once more. "THANK YOU!" shouts {o}, and raises {o.his} cup, and everybody drinks. It has saved you, and all of you know it.`),
  C('Dance until your shoes give up',`You dance with {n}, and with {o}, and with the cook, and with somebody's grandfather, who is the best of them all. When the sun comes up, you have one shoe left. It isn't yours.`,{people:both(4),xp:15},'do'),
  C('Slip out to the cookhouse, and help with the pots',`There are two people in there and forty pots. You roll up your sleeves. You can hear the songs through the wall, and you sing along with your arms in the water. Late in the night {n} and {o} come in to say thank you. They have brought you the best piece of the lamb.`,{people:both(6),xp:15},'do')]};
 return{...s,now:()=>{c.inv=1;c.k=3;W.did.wedinv=W.day;W.did.wedn=(W.did.wedn||0)+1;if(!c.log){c.log=1;logIt(`${first(id)} and ${first(o)} are married.`)}for(const[a,b]of[[id,o],[o,id]])if(L.n[a]){L.n[a]=L.n[a].filter(y=>!(y.o===b&&/^(wed|courting|in_love|glance)$/.test(y.t)));if(!L.n[a].length)delete L.n[a]}}}}
/* ---- not the first child any more (Mawk 31.12). nthWith: which child with this one, nthAll: which child in all. Texts for 2, 3, 4 and 5 or more. AGAIN is filled by ChatGPT's file later: {person: {key: {2:[..],3:[..],4:[..],5:[..]}}} ---- */
const own_=k=>ownBlood(k),nthWith=x=>(W.kids||[]).filter(k=>own_(k)&&k.by===x.by).length+1,nthAll=x=>(W.kids||[]).filter(own_).length+1;
const NUMW=['no','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve'],ORD=['','first','second','third','fourth','fifth','sixth','seventh','eighth','ninth','tenth','eleventh','twelfth'];
const lastKid=x=>{const L=(W.kids||[]).filter(k=>own_(k)&&(!x||k.by===x.by));return L.length?L[L.length-1]:null};
const agWords=(t,x,n)=>{const k=lastKid(x)||lastKid();return lwords(t,x.by,null,k).replace(/\{nth\}/g,ORD[n]||'next').replace(/\{num\}/g,NUMW[n]||'many').replace(/\{had\}/g,NUMW[n-1]||'many')};
const AGAIN={
any:{
 sign:{2:[`~You're standing with a herring in your hand, and all at once you have to put it down. You look at it. You know this feeling. The last time you blamed the fish for weeks.

"I'm not going to say it was you," you tell the herring. "Not this time."

{child} looks up from the floor. "Who are you talking to?" says {k.his} face.`,
 `You've been sick two mornings in a row, and you have salted the porridge twice. Somewhere in the back of your head a small door opens. Oh, you think. That. You have been here before.

The first time it was like falling into the fjord. This time it's more like finding a coat that you had forgotten, and it still fits. For now.`],
 3:[`You wake up, and your stomach turns, and you lie there and count on your fingers. You count once more. Then you start to laugh, quite quietly, because everybody else is asleep.

"Again?" says your aunt from the other side of the wall. You haven't said a single word.`],
 4:[`You put a slice of onion on your honey bread, and take a bite. It's wonderful. You stop chewing.

Your aunt has seen it. She gets up without a word, fetches the little hats, and puts them on the table in a row. She counts them. "I need more wool," says Bergny.`],
 5:[`You feel sick in the morning, and nobody asks if it was the fish. Nobody has blamed the fish in this house for years.

Oddveig is already sitting by the door. "I was only walking past," she says. She has brought her stick, her apron and a leek.`,
 `You're counting the bowls for supper, and you count one too many. You count again. Your hands have put out a bowl for somebody who isn't here yet.

You stand there with the last bowl in your arms. Then you feel the porridge from this morning turn over inside you, slowly, like a cat. "Oh, hello," you say.`,
 `The goat has followed you around since yesterday. It did that the last time, too, and the time before. It leans its whole weight against your leg and looks up at you.

"No," you say. The goat says nothing. You think about how you cried at breakfast, because the butter was so yellow. "Yes," you say. The goat lies down on your feet, as it always does when it has been right.`,
 `"Who has eaten all the pickled turnips?" your aunt shouts from the cellar. It becomes quiet in the house. One child after the other shakes its head. Then they all turn round and look at you.

You're still chewing. "Oh," says your aunt, who has come up the ladder. "So it's THAT kind of turnip thief."`]},
 tell:{2:[`~"Do you remember what I told you before {child} came?" you ask.

{n} stops in the middle of a step. He looks at {child}, who is trying to eat a shoe. He looks at you. "One more like that?" he says. "Perhaps a different one," you say. He sits down on the ground, takes the shoe away from {child}, and gets such a wide smile that he can hardly talk. "Then we need more shoes," says {n}.`,
 `"I have some news," you say. "You have heard it once before."

{n} has a bucket in each hand. He puts down one of them. He thinks. He puts down the other one. "The same news?" he asks. "The same news," you say. "But a new person."

He walks right through the puddle to get to you. "I was so scared the last time that I hardly had time to be glad," says {n} into your hair. "This time I'm going to do both at once."`],
 3:[`{n} takes one look at your face. "Again?" he says.

"Again," you say.

He starts to laugh, and you start to laugh, and {child} laughs loudest of all without knowing why. "I can't see how it happens," says {n}. You raise one eyebrow. "All right," he says. "I can."`],
 4:[`You haven't opened your mouth yet. {n} holds up four fingers and looks at you with a question in his eyes. You nod. He looks at his hand. "After the next one I shall have to use the other hand as well," he says.

Then he puts both arms around you, and you can feel that his heart is beating just as fast as the first time.`],
 5:[`"{n}," you say. "Is it a boy or a girl?" he asks. He has not even turned round.

"How did you know?"

"You have put the cradle back in its place." He dries his hands and comes over to you. "We've never got as far as carrying it out to the barn." He strokes your cheek with his thumb. "Welcome, number {num}," he tells your belly.`,
 `"Sit down," you tell {n}. "I'm sitting," he says. "Then you'd better stand up," you say, "because I need the chair." He looks at you. He looks at how you lower yourself down on it, with one hand on your back.

"Oh," says {n}. He gets a cushion. He gets another cushion. He runs around until you're sitting so high up that your feet don't reach the floor. "Is that better?" he asks, out of breath and beaming.`,
 `You've agreed on a sign, because there is always somebody listening in this house. You put a wooden spoon behind your ear. {n} sees it across the whole table. He drops the bread into the ale.

"What's the spoon for?" asks everybody. "Soup," the two of you say at the same time. Under the table he has got hold of your hand, and he doesn't let go of it until the food is cold.`]},
 she:{2:[`~{n} puts {child} on your arm, and then she puts one tiny sock on top. "That is too small for {k.him}," you say.

"Yes," says {n}. She waits. She has crossed her arms, and she is trying very hard not to smile. You look at the sock. You look at her. "OH," you say. "There it came," says {n} to {child}.`,
 `{n} is standing in the doorway with the cradle in her arms. It has been in the loft for a good while. There's a hen in it. "I need you to find another place for the hen," she says.

"Why?" you ask. {n} waits. You look at the cradle, and at the hen, and at {n}. The hen understands it first, and gets up. "Now you, love," says {n}.`],
 3:[`~"It's happened again," says {n}.

"What has?" you ask. She doesn't answer. She points at the first child, and then at the second, and then at her own belly. You have to sit down. "On the chair," she says. "Not on {child}."`,
 `"When do I eat raw turnip?" asks {n}. "You only eat raw turnip when..." you say, and then you stop. She is holding a turnip in her hand, and there is a big bite taken out of it.

"Again?" you say. "Again," says {n} with her mouth full. She holds it out to you. "Do you want some? No? More for us two."`],
 4:[`{n} is moving the beds around. You count them, and then you count the children, and there is one bed too many. "Is somebody coming to stay?" you ask.

"Yes," says {n}. "For about twenty years." She pushes the last bed into place with her hip and looks at you. "Close your mouth, love. You look just like {child}."`],
 5:[`"Guess what," says {n}. "Again?" you say. "Again," she says.

You take each other's hands and look out over the yard, where somebody is chasing a hen, and somebody is being chased by one. "Do you think that they will notice one more?" asks {n}. "The hen will," you say.`,
 `{n} is lying flat on her back in the grass. "Is something wrong?" you ask. "No," she says. "I'm enjoying it. In a few months I won't be able to get up again."

You lie down beside her. There's a cloud that looks like a sheep, and a lot of small clouds behind it. "How many do you count?" asks {n}. You count. "One more than yesterday," you say. She takes your hand and puts it on her belly. "Exactly," she says.`,
 `"I have told everybody else already," says {n}. "I'm sorry. The little ones guessed it, and then it was too late." You look round. There's a whole row of faces in the doorway, and all of them are holding their breath.

"Told me what?" you ask, as slowly as you can. "THAT WE'RE GETTING ANOTHER ONE!" they roar. {n} laughs until she has to hold on to you.`]}},
toste:{tell:{
 2:[`~Toste is sitting on the floor with {child} on his lap, and he is teaching {k.him} to be a boat. You sit down beside them. "She could use a crew," you say. "The boat."

He goes on rocking for a while. Then he stops. "A crew," he says slowly. He looks at your hands, which are lying on your belly. The boat has begun to pull his beard, and he doesn't notice. "I had got used to being this happy," he says. "I'd only just learned to walk with it. And now you come and put more on top."`,
 `~"Toste," you say, "I'm not eating fish today, either."

He puts down the knife. The last time it took him a long evening to find his voice again. This time it takes three breaths. "Two," he says. He holds {child} up in front of him, so that they are nose to nose. "Did you hear that? You're going to be somebody's big one. You'll have to teach them everything. Start with where I hide the honey."`,
 `Toste is sharpening the scythe. You wait until he has put it down. You learned that the last time. "There is going to be one more of us," you say.

He looks at his hands for a long time. "I thought that it was a thing that happened once," he says. "Like a star falling. You see it, and you're grateful, and you don't stand there and wait for another one." He looks up, and his eyes are shining. "And here you come with your apron full of them."`],
 3:[`You find Toste in the workshop. You don't say anything. You only stand there in the doorway, with a pickled turnip in one hand and the honey jar in the other.

Toste looks at the turnip. He looks at the honey. "At it again, are we?" he says.

"It seems so," you say. He laughs so much that he has to hold on to the bench, and then he has to dry his eyes, and it isn't only from laughing. "Three," he says. "For a man who was only going to stay until the ice broke up."`,
 `Toste has carved a third little animal on the edge of the cradle. You run your finger over it. "Who is this one for?" you ask. "I haven't told you anything yet."

"No," he says, and his ears turn red. "But you've cried over a duck twice this week. I'm slow, but I'm not THAT slow." He takes your hand and kisses it on the inside. "At it again, then?" he whispers. "At it again," you say.`],
 4:[`"I have to tell you something," you say. Toste lifts one finger. He goes to the door and calls the children in. They line up. He looks along the row, and moves everybody one step to the left. There is an open space at the end now, just wide enough.

"Is that about right?" he asks you, quite seriously. You nod. You can't get a word out. "Good," he says. His voice isn't quite steady. "Then nobody will have to stand in the draught."`],
 5:[`Toste has never been able to keep count of anything but verses. "Is it the {nth}?" he asks. "The {nth}," you say.

He sits quite still. "I had a long time when I didn't count anything," he says. "Winters. Roads. There wasn't any point in it. And now I lie awake at night and count feet, to see if everybody is at home." He leans his forehead against yours. "Two more, then. I'll have to begin a little earlier in the evening."`,
 `You put the last little hat on Toste's head while he is tuning the fiddle. It's far too small. It sits on the top like an egg cup.

He goes on playing. Then he feels with one hand, and finds the hat, and turns completely quiet. The children look at him. They look at you. "AGAIN?" they all say in one voice. "Again," says Toste happily. "Your mother and I have only one song, but we know it very well."`,
 `It's late. Toste believes that everybody is asleep. He is sitting by the cradle, which is empty, and he is rocking it with one foot while he mends a shoe. An old habit.

"You can go on with that," you say from the bed. The foot stops. "Can I?" he asks into the dark. "You can," you say. It's quiet for a long time. Then the cradle begins to creak again, slowly, and you hear him humming, out of tune, because he is smiling too much to do it properly.`,
 `"I had a dream about a flock of geese," says Toste at breakfast. "They landed on the roof, one after the other. And there was one more every time I looked." He stirs his porridge. "Do you think it means anything?"

You take his hand and put it on your belly. He sits there with his spoon in the air. "One more goose," he says, very quietly. "It was only the porridge that I'd been wondering about."`]}}};
const agBand=n=>Math.min(5,n);
/* written for one person (livN.json): text and three answers. Never the same twice before all of them have been used */
const LIV=@@LIVDATA@@,LIVN=LIV._near,SIBL=LIV._sib,VILL=LIV._vil,LOOKN=LIV._look,INVN=LIV._inv,FSTN=LIV._feast;for(const k of['_near','_sib','_vil','_look','_inv','_feast'])delete LIV[k];
/* whose words: the person's own, or those for the nature; the latter only for somebody who shares the hero's home */
const livHome=id=>W.spouse===id||taken()===id||flags.has('ho_with_'+id),livOf=(id,m)=>{const own=LIV[id]?[id]:[],N=livHome(id)?LIVN[id]||[]:[];return m>=5?[...own,...N]:own.length?own:N.slice(0,1)},livHas=(id,key)=>livOf(id,2).some(w=>LIV[w][key]);
const AGT={guesses:{2:'He Has Noticed Something',3:'He Has Noticed Something Again',4:'He Knows the Signs',5:'He Knows the Signs by Now'},belly:{2:'It Shows Again',3:'Again?',4:'Room for One More',5:'Everybody Knows Already'},kick:{2:'Hello in There',3:'Taking Turns',4:'Somebody Is Awake',5:'Everybody Wants a Turn'},heavy:{2:'Not Long Now, Again',3:'The Last Stretch',4:'Nearly There',5:'Slowly Does It'},after:{2:'Two of Them',3:'Three of Them',4:'Four of Them',5:'A Full House'}};
const kidsHome=not=>(W.kids||[]).filter(k=>own_(k)&&k!==not&&!gone(k)&&kage(k)>=2&&kage(k)<16).length;
/* key for the child that is on its way (x), or that has just come (born) */
function agLiv(key,x,born,elder){const K=(W.kids||[]).filter(k=>own_(k)&&!(born&&k.day===born.day)),all=K.length+1,n=K.filter(k=>k.by===x.by).length+1,who=elder||(key==='sign'?'hero':x.by),any=!!elder||key==='sign',m=any?all:n;if(m<2||!any&&m<5&&m!==all)return null;
 const b=agBand(m),S=any?[who]:livOf(who,m),L=S.flatMap(w=>((LIV[w][key]||{})[b]||[]).map((e,i)=>({...e,w,i}))),y=K.filter(k=>any||k.by===x.by).pop(),sm=y&&!gone(y)&&kage(y)>=1&&kage(y)<5,home=kidsHome(born),U=W.agu||(W.agu={}),id=i=>[L[i].w,key,b,L[i].i].join('.'),fit=L.map((e,i)=>i).filter(i=>(!L[i].s||sm)&&(L[i].k||0)<=home),fresh=S.map(w=>fit.filter(i=>L[i].w===w&&!U[id(i)])).find(a=>a.length),I=fresh||fit;
 if(!I.length)return null;const low=Math.min(...I.map(i=>U[id(i)]||0));if(low&&I.length<3&&/^(tell|she|sign|birth|heavy)$/.test(key)&&low%2)return null;const J=I.filter(i=>(U[id(i)]||0)===low),i=J[Math.floor(Math.random()*J.length)],e=L[i],w=t=>lwords(t,x.by,null,y).replace(/\{nth\}/g,ORD[m]||'next').replace(/\{num\}/g,NUMW[m]||'many').replace(/\{had\}/g,NUMW[m-1]||'many');U[id(i)]=low+1;
 return{n:m,t:w(e.t),r:e.r.map(([a,c])=>[w(a),w(c)]),title:(AGT[key]||{})[b]}}
const agAns=(e,eff)=>e.r.map(([a,b],j)=>ch(a,b,{xp:15,...eff},/^(Ask|Tell|Say|Promise|Explain|Admit|Thank|Whisper|Suggest|Agree|Confess|Answer|Announce|Remind|Break the news|Call|Tease|Offer to (?!help))/.test(a)?'talk':'do'));
const agPart=x=>({...person(x.by),id:'partner',real:x.by,name:first(x.by),img:pimg(x.by),fixed:1});
/* belly, kick, heavy: one small scene each */
function agMid(key,x,o){const e=agLiv(key,x);return e&&mk(key==='heavy'?'fheavy_'+x.by:key,e.title,[agPart(x),person('bergny')],e.t,agAns(e,{people:[{id:x.by,bond:7}]}),o)}
/* he understands it before anybody has said a word */
function agGuess(x){const e=agLiv('guesses',x);if(!e)return null;x.told=W.day;x.know=x.know||W.day;if(x.by===W.spouse)flags.add('ho_expecting');return mk('dad_sees',e.title,[agPart(x),person('bergny')],e.t,agAns(e,{people:[{id:x.by,bond:8}]}))}
/* the first weeks with one more */
function agAfter(){const d=k=>W.day-k.day,i=(W.kids||[]).findIndex(k=>own_(k)&&!k.fa&&!k.fs&&k.day!=null&&d(k)>=8&&d(k)<60&&!gone(k)&&livHas(k.by,'after'));if(i<0)return null;const k=W.kids[i],e=agLiv('after',{by:k.by},k);if(!e)return null;
 return{...mk('fafter_'+i,e.title,[agPart(k),person('bergny')],e.t,agAns(e,{people:[{id:k.by,bond:7}]}),{pic:'p1_1',fx:'fire'}),now:()=>{for(const z of W.kids)if(z.day===k.day){z.fa=W.day;if(e.n>2)z.fs=W.day}}}}
/* the aunt or the old midwife hears that there is one more, and a brother or sister does */
const ELD={bergny:{2:'Telling Your Aunt',3:'Your Aunt Hears It Again',4:'Your Aunt Is Ready',5:'Your Aunt Has Lost Count'},oddveig:{2:'Oddveig Is Needed Again',3:'Oddveig Is Not Surprised',4:'Oddveig Knows the Way',5:'Oddveig Comes Straight to the Point'}};
function agElder(x,id){const e=agLiv('news',x,null,id);return e&&mk('news_'+id,ELD[id][agBand(e.n)],[person(id)],e.t,agAns(e,{people:[{id,bond:6}]}),{pic:id==='oddveig'&&e.n<4?'p1_2':'p1_1'})}
function agSib(){const U=W.agu||(W.agu={}),A=[];(W.kids||[]).forEach((k,i)=>{const a=kage(k);if(gone(k)||a<2||a>17)return;const b=a<6?'small':a<12?'child':'teen';SIBL[b].forEach((e,j)=>A.push({k,i,e,id:'sib.'+b+j,u:(U['sib.'+b+j]||0)*10+(k.sn||0)}))});if(!A.length)return null;
 const low=Math.min(...A.map(a=>a.u)),J=A.filter(a=>a.u===low),{k,i,e,id}=J[Math.floor(Math.random()*J.length)];U[id]=(U[id]||0)+1;k.sn=(k.sn||0)+1;
 return mk('sib_'+i,k.name+' Hears the News',[kidCast(k,i)],e.t,agAns(e,{}))}
function agFamily(x){if(PASSING||!x.told||nthAll(x)<2||mon(x)>7)return null;const s=x.s,d=W.day-x.told;
 if(d>=3&&!s.eld){s.eld=W.day;const e=agElder(x,livHome(x.by)&&(x.day+nthAll(x))%2?'oddveig':'bergny');if(e)return e}
 if(d>=10&&!s.sib){s.sib=W.day;return agSib()}return null}
/* whose words at the birth: the partner's, the aunt's or Oddveig's, in turn */
function agBirth(x){const L=carrier(x)&&livHome(x.by)?['','bergny','oddveig']:[''],r=(x.day+nthAll(x))%L.length;for(const w of[...L.slice(r),...L.slice(0,r)]){const e=w?agLiv('birth',x,null,w):agLiv('birth',x);if(e)return{...e,elder:w}}return null}
/* people in the village see it, and have one thing to say about it */
function villageSay(id){const x=pregs().find(x=>x.told&&mon(x)>=5&&x.by!==id);if(!x||!VILL[id]||nthAll(x)<2||comp()===id)return'';const V=W.vil||(W.vil={});if(V[id]!=null&&W.day-V[id]<900)return'';V[id]=W.day;return VILL[id]}
/* the words for this child, from the person's own, or from those that fit anybody */
function agText(key,x,n){if(n<2)return'';const b=agBand(n),L=[...((AGAIN[x.by]||{})[key]||{})[b]||[]],G=(AGAIN.any[key]||{})[b]||[],k0=lastKid(x)||lastKid(),sm=k0&&!gone(k0)&&kage(k0)>=1&&kage(k0)<5,ok=A=>A.filter(t=>t[0]!=='~'||sm).map(t=>t.replace(/^~/,'')),M=ok(L).length?ok(L):ok(G);return M.length?agWords(pick('ag_'+(ok(L).length?x.by:'any')+key+b,M),x,n):''}
const AGSAY=[
 ['Laugh, and say that you both ought to have known',`"We're not very quick, you and I," you say. "No," says {n}. "But we're thorough." You stand there and lean on each other until somebody small wants to know what is so funny.`],
 ['Ask where in the world everybody is going to sleep',`You walk through the house together and measure with your steps. There is room under the loft, if one moves the loom. There is room by the wall, if nobody turns over. "Or we take the goat's place," says {n}. The goat has heard it. It lies down, very firmly.`],
 ['Say that you are tired, and glad, and tired',`"In that order?" asks {n}. "Tired first and last," you say. "Glad in the middle." {n} gets you to sit down, and puts a cloak around you, and then the children are led out of the house on tiptoe. You sleep until dark. There is porridge on the ceiling when you wake up, but it was well meant.`],
 ['Call the children, and let them hear it, too',`They take it very differently. One of them cheers. One of them wants to know if it is possible to get a dog instead. {n} promises that it is not a question of either or, and sees too late what has just been promised.`],
 ['Hold each other for a moment before anybody comes in',`You get as far as four breaths. Then the door flies open, and somebody needs help with a frog. "We'll go on with this later," {n} whispers in your ear.`]];
function agScene(x,t,n){const e=agLiv(x.w==='hero'?'tell':'she',x), id=x.by,nm=first(id),p={...person(id),id:'partner',real:id,name:nm,img:pimg(id),fixed:1},i=n%AGSAY.length,many=(W.kids||[]).filter(k=>own_(k)&&kage(k)>=2).length;x.told=W.day;x.know=x.know||W.day;if(id===W.spouse)flags.add('ho_expecting');
 const L=[0,1,2,3,4].map(j=>AGSAY[(i+j)%5]).filter(a=>many>1||!/children/.test(a[0]+a[1])).slice(0,3);
 return mk('tell_'+id,n===2?'One More':n===3?'At It Again':n===4?'Number Four':'The Usual News',[p,person('bergny')],e?e.t:t,e?agAns(e,{people:[{id,bond:8}]}):L.map(([a,b],j)=>ch(a,agWords(b,x,n),{people:[{id,bond:8}],xp:15},j?'do':'talk')),{})}
/* the hero knows it at once now */
function signMore(x,cast){const n=nthAll(x),e=agLiv('sign',x),t=e?e.t:agText('sign',x,n);if(!t)return null;const a=first(x.by);return mk('sign_self',n===2?'Not the Fish, This Time':n===3?'You Know This Feeling':n===4?'Number Four':'The Usual Signs',cast,t,e?agAns(e,{knows:x.by,flags:['ho_exp'],xp:10}):[
 ch('Put a hand on your belly and say good morning',`"Good morning," you say. "It's a bit crowded here, but the people are nice." Nobody answers yet. That will come.`,{knows:x.by,flags:['ho_exp'],xp:10}),
 ch(`Decide to let ${a} work it out alone`,`You wonder how long it will take. Your aunt says four days. Oddveig says that he will see it when somebody puts the child in his arms. They bet a cabbage on it.`,{knows:x.by,flags:['ho_exp'],xp:10}),
 ch('Ask your aunt how many she thinks there will be in the end',`Bergny looks out of the window for a while. "Your grandmother stopped when she ran out of names," she says. "She had given two of them the same one before she noticed."`,{knows:x.by,flags:['ho_exp'],people:[{id:'bergny',bond:4}],xp:10})])}
/* from the third child there is only one small scene between the news and the birth, a different one each time */
function calmPreg(x){const n=nthAll(x),s=x.s||(x.s={});if(n<3||!x.told||s.calm)return;s.calm=1;if(livHas(x.by,'kick')){const no=['belly','kick','fh'][n%3];for(const k of['fd','fd2','fb','fk',no])if(!s[k])s[k]=W.day;return}let keep=['belly','kick','fd2','fb','fd'][n%5];if(keep==='fb'&&!carrier(x))keep='kick';for(const k of['belly','kick','fd','fd2','fb','fk','fh'])if(k!==keep&&!s[k])s[k]=W.day}
const BIRTHOPEN={1:`Nine months have gone by, and now it is time. Oddveig is the first one through the door, with her sleeves rolled up.`,
2:`Nine months have gone by, and now it is time. Everybody knows what to do this time. That is why four people run to fetch the same bucket. Oddveig waits in the doorway until they have finished. "Good," she says, and rolls up her sleeves.`,
3:`It is time. Oddveig hasn't been sent for. She is already sitting by the fire with her sleeves rolled up, and she has eaten half of the cheese. "The third one never waits for anybody," she says. "So I came yesterday."`,
4:`It is time. Your aunt puts the water on without looking up from her sewing. The goat walks out into the barn on its own. It knows how this goes. "Are we ready?" asks Oddveig. The whole house answers yes.`,
5:[`It is time again. Oddveig has got her own hook by the door now, for her apron. She hangs up her shawl, washes her hands, and says good day to all the children by name. She only gets two of the names wrong. "Well, then," she says. "Who have we got today?"`,
`It is time. The older ones know what to do. One of them fetches water, one of them fetches Oddveig, and one of them stands on a stool by the door and tells everybody who comes that they must wipe their feet. Nobody has asked for that. Oddveig wipes her feet.`,
`It is time, in the middle of supper, of course. Your aunt lifts the pot off the fire with one hand and hangs up the kettle with the other. "Eat up," she says to the rest of them. "When you have finished, there will be one more of us." Oddveig comes in and takes a dumpling on her way past the table.`]};
const BIRTHEND={2:`\n\nYour aunt counts the chairs, and then she counts the children. "We are going to need a longer table," she says.`,
3:`\n\n"The table is long enough," says your aunt. "It's the bench that is too short." She has already sent somebody for a plank.`,
4:`\n\nYour aunt takes down the little spoons. There is one too few. She looks at it for a moment, and then she goes and gets her own from when she was small.`,
5:`\n\n"One more," says your aunt to the wall, where she cuts a notch for each of them. There is hardly any wall left. "We can start on the door," says Bergny.`};
const bornOpen=n=>{const o=BIRTHOPEN[agBand(n)];return typeof o==="string"?o:pick("bo5",o)};
