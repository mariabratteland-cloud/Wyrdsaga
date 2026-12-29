/* gods who walk among people (Mawk 29.12, part 13). Now and then one of them comes to Alder Bay for two days: on a road in the daytime, in the hall in the evening.
   A sign in the morning tells it. In the grove the hero can lay down an offering and call on one. Good friends visit each other's dreams.
   Frigg and Eir come when a hero is giving birth. Data: gods_src.py -> gods.json, people: crowd_d.py, words: dialog13 */
const GD=@@GODSDATA@@,GODS=Object.keys(GD.sign),isGod=id=>GODS.includes(id),godOut=id=>isBeing(id)?beingOut(id):!meant(id)?false:!isGod(id)||!!W.god&&W.god.id===id&&W.day>=W.god.a&&W.day<=W.god.b,
 nameOf=id=>(isGod(id)||isBeing(id))&&!W.bond[id]?'a stranger':first(id),godComes=(id,day)=>{W.god={id,a:day,b:day+1}};
/* every morning: is a god on the road? */
function godDay(){if(!flags.has('ho_start_done'))return'';if(W.god&&W.day>W.god.b){W.godLast=W.god.b;W.god=null}
 if(!W.god&&W.day>4&&W.day-(W.godLast||0)>=3&&Math.random()<.28){const L=GODS.flatMap(id=>Array(pregs().some(x=>x.by===id)||lovers().includes(id)?4:id===W.godWas?0:1).fill(id));W.godWas=L[Math.floor(Math.random()*L.length)];godComes(W.godWas,W.day)}
 return W.god&&W.god.a===W.day?GD.sign[W.god.id]+(W.godSeen?'':' Somebody unusual must be on the road today.'):''}
/* the offering in the grove */
if(HP&&HP.scenes&&!HP.scenes.some(s=>s.id==='god_call'))HP.scenes.push({id:'god_call',title:'An Offering in the Grove',label:'Leave an offering, and call on one of the gods (1 food)',k:'adv',at:'grove',who:'thorolf',time:[],repeat:true,adult:false,where:['forest'],season:[],needs:{food:1,day:4,flags:['ho_start_done']},cast:[],start:'a',steps:{a:{pic:'p2_2',text:'The big stone under the ash tree is worn smooth on top. People have laid their gifts here for longer than anybody can remember. It is quiet, but it is the kind of quiet where somebody is listening.\n\nWho do you want to call on?',choices:GODS.map(id=>({t:GD.call[id][0],k:'do',roll:null,lose:null,win:{text:GD.call[id][1]+'\n\nYou have a feeling that somebody will be on the road tomorrow.',effects:{food:-1,xp:3,god:id}}}))}}});
/* a dream about a god who knows you well */
function godDream(){W.dreamt=W.dreamt||{};if(W.day-(W.dreamt.last||-99)<9)return null;const L=[...GODS,...Object.keys(BE.dream)].filter(id=>(W.bond[id]||0)>=60&&W.day-(W.dreamt[id]||-99)>45);if(!L.length||Math.random()>.2)return null;const id=L[W.day%L.length],n=first(id),q=s=>words(s,id);
 return{ev:1,now:()=>{W.dreamt=W.dreamt||{};W.dreamt[id]=W.dreamt.last=W.day},...mk('gdream_'+id,'A Dream with a Guest in It',[person(id)],GD.dream[id]||BE.dream[id],[
  ch('Stay in the dream as long as you can',q('You stay. You talk about small things, the way you do with somebody you know well, and it is a long time since anything was so easy. When the dream begins to grow thin at the edges, {n} lifts a hand to you.\n\nYou wake up with your own hand in the air.'),{people:[{id,bond:4}],xp:10}),
  ch(`Ask ${n} to come and see you soon`,q('"I was only waiting for you to ask," says {n}. {p.He} is already looking for {p.his} shoes when you wake up.'),{people:[{id,bond:3}],...(isGod(id)?{god:id}:{lure:id})}),
  isBeing(id)?ch(`Ask ${n} to show you something that no human has seen`,q('{n} thinks about it, and then {p.he} smiles. "Shut your eyes," {p.he} says. "Yes, in the dream as well." You shut them. For one moment you see the world the way {p.he} sees it, and it is much bigger, and nothing in it is quite silent.\n\nWhen you wake up, you have forgotten nearly all of it. But the porridge tastes better than it usually does.'),{people:[{id,bond:5}],xp:15},'exp'):
  ch(`Ask ${n} what it is like to be a god`,q('{n} thinks about it for a long time. "A lot of people talk to you," {p.he} says at last. "Very few of them ask how you are." So you ask. You are given an answer, too, a long and honest one.\n\nIn the morning you cannot remember the words. But you remember that {p.he} was glad.'),{people:[{id,bond:5}],xp:15},'exp')],{pic:'p1_1',day:false,fx:'fire'})}}
/* the love stories of the gods: now and then with somebody grown in the village who is free. Only the two of them tell it. They do not marry */
function godLife(){const L=lives(),R=Math.random,d=W.day;if(!flags.has('ho_start_done'))return;
 for(const c of L.c.filter(c=>c.god))if(d-c.d>60&&R()<1/40)part(c);
 if(d>20&&R()<1/60&&!L.c.some(c=>c.god)){const G=GODS.filter(id=>CR[id]&&W.bond[id]&&!heroTie(id)&&!courted(id)&&!carries(id)),g=anyOf(G),V=g?Object.keys(HP.town.talks).filter(id=>!isGod(id)&&single(id)&&lasting(id)&&suits(g,id)):[];if(!V.length)return;const v=anyOf(V);
  if(R()<.5){bothTell(g,v,'hooked');if(R()<.2)begin(g,v,0)}else{L.c.push({a:g,b:v,s:2,d,god:1});tellLater(g,'in_love',v);tellLater(v,'courting',g)}}}
/* those who help a hero who is giving birth: Frigg, Eir, and now and then the dís of the family, the nisse or the seeress. A new one every time */
const HELPER=[['frigg',0],['eir',0],['guardian',1],['frigg',1],['eir',1],['nisse',1],['frigg',2],['eir',2],['volva',2],['frigg',3],['eir',3],['guardian',3]],
 birthHelp=x=>{if(!carrier(x))return null;const[id,k]=HELPER[pfNo(x)%HELPER.length],h=(LF.own[id]||{}).helps;return h&&h[k]?{id,text:h[k].text}:null};

/* a night with a god (Mawk 29.12). It takes a high bond, or a god who has taken an interest in the hero. How much it takes depends on who the god is (GD.woo: need, hard, stat).
   What catches their eye: the ability they admire, answers that they like, and a little luck that is the same through the whole journey. Nobody marries a god.
   The god asks after some flirting, and the hero says yes, no or perhaps next time. A no may disappoint, but it never costs bond and never counts for the ending */
function godKeen(id){const w=GD.woo[id];W.godSaid=W.godSaid||{};if(!w||!grown(person(id))||!likesMe(id)||!iLike(id))return false;const luck=[...String(W.jid||'')+id].reduce((a,c)=>(a*31+c.charCodeAt(0))%997,7)%10,like=(RE.who[id]||[])[1];
 return flags.has('ho_night_'+id)||luck+2*Math.max(0,bon(w.stat))+Math.min(6,2*((W.re||{})[id+like]||0))>=w.hard}
const godReady=id=>!!GD.woo[id]&&(!!trick('charm')||(W.bond[id]||0)>=GD.woo[id].need||godKeen(id)),godStay=id=>'gno_'+id+'_'+(W.god?W.god.a:0);
function godWoo(id){const n=first(id),w=GD.woo[id],sd=(W.godSaid=W.godSaid||{})[id];if(W.did[godStay(id)])return[];
 if(!godReady(id))return W.did['gfl_'+id]===W.day?[]:[{t:`Flirt with ${n}`,k:'talk',note:'You need to know each other better before it can become more',win:{text:w.slow,effects:{did:'gfl_'+id,people:[{id,bond:3}]},next:'more'}}];
 return[{t:sd==='maybe'?`Tell ${n} that you have thought about it`:`Flirt with ${n}`,k:'talk',go:()=>godOffer(id)}]}
/* three answers. "stay" = the god does not ask again during this visit */
function godNo(id){const n=first(id),w=GD.woo[id];return[ch('Say no',w.sad,{did:godStay(id),said:[id,'no']}),ch('Say perhaps, next time',w.maybe,{did:godStay(id),said:[id,'maybe']})]}
function godOffer(id){const n=first(id),w=GD.woo[id],tk=taken(),oth=tk&&tk!==id?tk:'',open=flags.has('ho_open_'+oth),again=flags.has('ho_night_'+id),mb=(W.godSaid||{})[id]==='maybe';
 const pre=!oth?'':open?`"And ${first(oth)} knows?" asks ${n}. "${first(oth)} knows," you say.\n\n`:`"What about ${first(oth)}?" asks ${n}. "That is mine to carry," you say. ${n} looks at you for a moment, and nods.\n\n`;
 const kids=young()?'\n\nYour aunt has taken the whole household to Oddveig\'s for the night, and the young ones have already decided which stories they want to hear.':'';
 const yes=ch(loved(id)?'Say yes, and make love':'Say yes to a night together',pre+(W.part===2?'':'You say yes. You agree to meet when it gets dark, and the day has never been so long.\n\n')+(again?words(oneOf(COME),id):CR[id].come)+kids,{intimacy:id,sleep:1,said:[id,'yes'],people:[{id,bond:6}],...(oth&&!open?{hurt:{id:oth,by:id}}:{})});yes.note=oth&&!open?`You belong with ${first(oth)}, who will hear about this`:'This ends the day';
 return mk('gask_'+id,again?'Once More':'What a God Would Like to Ask',[person(id)],again?words('{n} looks at you, and does not look away again. "I have thought about you on the road," {p.he} says. "Would you like to spend tonight with me, too?"',id):(mb?`You have thought about it since the last time, and ${n} can see it on you.\n\n`:'')+w.offer,[yes,...godNo(id)],{pic:(HP.town.places.find(p=>p[0]===W.here)||[])[2]||'p1_1',day:W.part!==2})}
