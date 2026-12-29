/* gods who walk among people (Mawk 29.12, part 13). Now and then one of them comes to Alder Bay for two days: on a road in the daytime, in the hall in the evening.
   A sign in the morning tells it. In the grove the hero can lay down an offering and call on one. Good friends visit each other's dreams.
   Frigg and Eir come when a hero is giving birth. Data: gods_src.py -> gods.json, people: crowd_d.py, words: dialog13 */
const GD=@@GODSDATA@@,GODS=Object.keys(GD.sign),isGod=id=>GODS.includes(id),godOut=id=>!isGod(id)||!!W.god&&W.god.id===id&&W.day>=W.god.a&&W.day<=W.god.b,
 nameOf=id=>isGod(id)&&!W.bond[id]?'a stranger':first(id),godComes=(id,day)=>{W.god={id,a:day,b:day+1}};
/* every morning: is a god on the road? */
function godDay(){if(!flags.has('ho_start_done'))return'';if(W.god&&W.day>W.god.b){W.godLast=W.god.b;W.god=null}
 if(!W.god&&W.day>4&&W.day-(W.godLast||0)>=3&&Math.random()<.28){const L=GODS.flatMap(id=>Array(pregs().some(x=>x.by===id)||lovers().includes(id)?4:id===W.godWas?0:1).fill(id));W.godWas=L[Math.floor(Math.random()*L.length)];godComes(W.godWas,W.day)}
 return W.god&&W.god.a===W.day?GD.sign[W.god.id]+(W.godSeen?'':' Somebody unusual must be on the road today.'):''}
/* the offering in the grove */
if(HP&&HP.scenes&&!HP.scenes.some(s=>s.id==='god_call'))HP.scenes.push({id:'god_call',title:'An Offering in the Grove',label:'Leave an offering, and call on one of the gods (1 food)',k:'adv',at:'grove',who:'thorolf',time:[],repeat:true,adult:false,where:['forest'],season:[],needs:{food:1,day:4,flags:['ho_start_done']},cast:[],start:'a',steps:{a:{pic:'p2_2',text:'The big stone under the ash tree is worn smooth on top. People have laid their gifts here for longer than anybody can remember. It is quiet, but it is the kind of quiet where somebody is listening.\n\nWho do you want to call on?',choices:GODS.map(id=>({t:GD.call[id][0],k:'do',roll:null,lose:null,win:{text:GD.call[id][1]+'\n\nYou have a feeling that somebody will be on the road tomorrow.',effects:{food:-1,xp:3,god:id}}}))}}});
/* a dream about a god who knows you well */
function godDream(){W.dreamt=W.dreamt||{};if(W.day-(W.dreamt.last||-99)<9)return null;const L=GODS.filter(id=>(W.bond[id]||0)>=60&&W.day-(W.dreamt[id]||-99)>45);if(!L.length||Math.random()>.2)return null;const id=L[W.day%L.length],n=first(id),q=s=>words(s,id);
 return{ev:1,now:()=>{W.dreamt=W.dreamt||{};W.dreamt[id]=W.dreamt.last=W.day},...mk('gdream_'+id,'A Dream with a Guest in It',[person(id)],GD.dream[id],[
  ch('Stay in the dream as long as you can',q('You stay. You talk about small things, the way you do with somebody you know well, and it is a long time since anything was so easy. When the dream begins to grow thin at the edges, {n} lifts a hand to you.\n\nYou wake up with your own hand in the air.'),{people:[{id,bond:4}],xp:10}),
  ch(`Ask ${n} to come and see you soon`,q('"I was only waiting for you to ask," says {n}. {p.He} is already looking for {p.his} shoes when you wake up.'),{people:[{id,bond:3}],god:id}),
  ch(`Ask ${n} what it is like to be a god`,q('{n} thinks about it for a long time. "A lot of people talk to you," {p.he} says at last. "Very few of them ask how you are." So you ask. You are given an answer, too, a long and honest one.\n\nIn the morning you cannot remember the words. But you remember that {p.he} was glad.'),{people:[{id,bond:5}],xp:15},'exp')],{pic:'p1_1',day:false,fx:'fire'})}}
/* the love stories of the gods: now and then with somebody grown in the village who is free. Only the two of them tell it. They do not marry */
function godLife(){const L=lives(),R=Math.random,d=W.day;if(!flags.has('ho_start_done'))return;
 for(const c of L.c.filter(c=>c.god))if(d-c.d>60&&R()<1/40)part(c);
 if(d>20&&R()<1/60&&!L.c.some(c=>c.god)){const G=GODS.filter(id=>CR[id]&&W.bond[id]&&!heroTie(id)&&!courted(id)&&!carries(id)),g=anyOf(G),V=g?Object.keys(HP.town.talks).filter(id=>!isGod(id)&&single(id)&&lasting(id)&&suits(g,id)):[];if(!V.length)return;const v=anyOf(V);
  if(R()<.5){bothTell(g,v,'hooked');if(R()<.2)begin(g,v,0)}else{L.c.push({a:g,b:v,s:2,d,god:1});tellLater(g,'in_love',v);tellLater(v,'courting',g)}}}
/* Frigg and Eir take turns to help a hero who is giving birth */
const birthHelp=x=>{if(!carrier(x))return null;const i=pfNo(x),id=i%2?'eir':'frigg',h=(LF.own[id]||{}).helps;return h?{id,text:h[(i>>1)%h.length].text}:null};
