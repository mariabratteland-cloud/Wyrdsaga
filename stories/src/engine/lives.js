/* people have lives of their own (Mawk 28.12): grown-ups in Alder Bay fall in love, spend nights together, marry, quarrel and have children, while the hero is somewhere else.
   The hero only hears about it from the people themselves: when they meet again, or when a companion comes along. Nobody gossips about a pregnancy: it is told, seen or sensed.
   Aunt Bergny, the children and Toste are never part of it. Texts: lives_src.py -> lives.json */
const LF=@@LIVESDATA@@,NEVER=['bergny','leif','toste','odin','thor','loki','freyr','njord','heimdall','bragi','freyja','skadi','gefjon','frigg','eir','nisse','volva','guardian'],KIN=[['torgrim','ylva'],['hroar','ubbe']],STORY=['ylva','rurik','vigdis','aslak','alva','yusuf'],
 SENSE_={'wolf-kin':'Wolf-kin',huldr:'Hulder','light elf':'Light elf',hidden:'Hidden-folk-born','troll-born':'Troll-born',huldrekall:'Huldrekall-born','huldrekall-born':'Huldrekall-born',changeling:'Changeling','dark elf':'Dark elf','sea-born':'Sea-born','fossegrim-born':'Fossegrim-born'};
const lives=()=>W.lives||(W.lives={c:[],p:[],k:[],n:{},f:{}}),mateOf=(c,id)=>c.a===id?c.b:c.a,pairOf=id=>lives().c.find(c=>c.a===id||c.b===id),carries=id=>lives().p.find(x=>x.f===id),
 same=(a,b,c)=>(c.a===a&&c.b===b)||(c.a===b&&c.b===a),isW=id=>person(id).gender==='woman';
/* steady = sweethearts or married. Then they say no to the hero, unless the cheat for allure is on */
const steady=id=>{const c=pairOf(id);return c&&c.s>1?c:null},held=id=>!trick('charm')&&!!steady(id);
/* the hero always comes first: nobody the hero is together with, or has flirted with lately, finds somebody else */
const heroTie=id=>taken()===id||lovers().includes(id)||pregs().some(x=>x.by===id)||flags.has('ho_'+id+'_love');
const courted=id=>{const f=lives().f;if(!flags.has('ho_flirt_'+id)&&!flags.has('ho_night_'+id))return false;if(f[id]==null)f[id]=W.day;return W.day-f[id]<180};
const inTown=id=>meant(id)&&(CR[id]&&CR[id].new&&!isBeing(id)||!!W.bond[id]);
const single=id=>!NEVER.includes(id)&&!!HP.town.talks[id]&&grown(person(id))&&inTown(id)&&!heroTie(id)&&!courted(id)&&!pairOf(id)&&(id!=='drifa'||flags.has('ho_drifa_free'));
/* the six with a love story of their own wait a year for the hero, unless the hero has chosen somebody else */
const lasting=id=>!(STORY.includes(id)&&!taken()&&W.day<360)&&!(/^(alva|ubbe)$/.test(id)&&flags.has('ho_barrel_done')&&!heroTie('alva'));
const likes_=(a,b)=>{const l=CR[a]?CR[a].likes:'all';return l==='all'||(l==='women')===isW(b)};
const suits=(a,b)=>{if(a===b||KIN.some(k=>k.includes(a)&&k.includes(b))||!likes_(a,b)||!likes_(b,a))return false;const x=person(a).age,y=person(b).age;return x==='ancient'||y==='ancient'||Math.abs(x-y)<=20};
/* only a woman can carry a child, and only a man can be the father */
const canCarry=id=>isW(id)&&(person(id).age==='ancient'||person(id).age<46)&&!carries(id)&&!pregs().some(x=>x.by===id)&&!lives().k.some(k=>k.f===id&&W.day-k.day<330),
 begin=(a,b,near)=>{if(isW(a)===isW(b))return;const[f,mm]=isW(a)?[a,b]:[b,a];if(canCarry(f))lives().p.push({f,m:mm,day:W.day,near:near?1:0,r:40+Math.floor(Math.random()*36),w:near?5+Math.floor(Math.random()*16):25+Math.floor(Math.random()*66),kf:0,km:0,hk:0,s:{}})};
/* something to tell. A newer thing about the same two replaces the older one, but a wedding and a child are always told */
function tellLater(id,t,o,x){const n=lives().n,L=(n[id]||[]).filter(y=>y.t==='newborn'||y.o!==o||y.t==='wed'&&t!=='over');L.push({t,o,d:W.day,...x});n[id]=L.filter(y=>y.t!=='newborn').slice(-2).concat(L.filter(y=>y.t==='newborn').slice(-2)).sort((a,b)=>a.d-b.d||(b.t==='newborn')-(a.t==='newborn'))}
const bothTell=(a,b,t,x)=>{tellLater(a,t,b,x);tellLater(b,t,a,x)};
function part(c,quiet){const L=lives();L.c=L.c.filter(x=>x!==c);if(c.s>1&&!quiet)bothTell(c.a,c.b,'over');else for(const id of[c.a,c.b])if(L.n[id])L.n[id]=L.n[id].filter(y=>y.t!=='in_love')}
const anyOf=L=>L[Math.floor(Math.random()*L.length)];
/* one day in the lives of the others */
function liveDay(){if(!HP||!W||!flags.has('ho_start_done'))return;const L=lives(),R=Math.random,d=W.day;oldPair();farmDay();tlDay();ownDay();wishDay();bgDay();bfDay();
 for(const c of [...L.c])if(taken()&&(taken()===c.a||taken()===c.b)||c.s<3&&(heroTie(c.a)||heroTie(c.b)))part(c);
 if(d>3&&R()<1/16){const night=R()<.35,ok_=night?single:id=>single(id)&&lasting(id);if(night||L.c.filter(c=>!c.god).length<9){const A=Object.keys(HP.town.talks).filter(ok_),a=anyOf(A),C=a?A.filter(b=>suits(a,b)):[];if(C.length){const b=anyOf(C);if(night){bothTell(a,b,'glance');if(R()<.2)begin(a,b,0)}else{L.c.push({a,b,s:1,d});tellLater(a,'in_love',b)}}}}
 for(const c of [...L.c]){/* a quarrel that the hero has heard about, is made up again after a while */if(c.mu&&d>=c.mu){delete c.mu;if(!(L.n[c.a]||[]).length&&!(L.n[c.b]||[]).length)bothTell(c.a,c.b,'made_up')}if(c.god)continue;const n=d-c.d,kids=L.k.filter(k=>same(k.f,k.m,c)).length;
  if(c.s===1){if(n>12&&R()<1/35){if(R()<.8){c.s=2;c.d=d;bothTell(c.a,c.b,'courting')}else part(c,1)}continue}
  if(c.s===2&&n>90&&![c.a,c.b].includes('alva')&&R()<1/(carries(c.a)||carries(c.b)?40:150)){c.s=3;c.d=d;bothTell(c.a,c.b,'wed');continue}
  if(R()<(c.s===3?1/400:1/140)&&!c.mu&&!(L.n[c.a]||[]).length)bothTell(c.a,c.b,'quarrel');
  else if(c.s===2&&!c.arc&&!kids&&!carries(c.a)&&!carries(c.b)&&R()<1/420){part(c);continue}
  if(kids<3&&R()<(c.s===3?.07:.035)/30)begin(c.a,c.b,1)}
 for(const x of [...L.p]){const n=d-x.day,sees=id=>{const B=BLOOD[SENSE_[person(id).being]];return B&&n>=(B[0]===1?12:40)};
  if(!x.kf&&(sees(x.f)||n>=x.r))x.kf=d;
  /* the father: he senses it, he sees it (Rurik knows his ewes), she tells him, or the belly does */
  if(!x.km&&(x.near&&sees(x.m)||x.m==='rurik'&&n>=60||x.kf&&d-x.kf>=x.w||n>=150))x.km=d;
  if(n>=270)birth_(x)}}
function birth_(x){const L=lives(),girl=Math.random()<.5,k={name:anyOf(babyNames(girl)),gender:girl?'girl':'boy',f:x.f,m:x.m,day:W.day,hk:0};hairInit(k,x.f,x.m);L.p=L.p.filter(y=>y!==x);L.k.push(k);bothTell(x.f,x.m,'newborn',{k:k.name});
 if(!pairOf(x.f)&&!pairOf(x.m)&&[x.f,x.m].every(id=>single(id)&&lasting(id))&&Math.random()<.5){L.c.push({a:x.f,b:x.m,s:2,d:W.day});bothTell(x.f,x.m,'courting')}}
/* Alva and Ubbe have their own story (ARC in time.js). It used to be told by the storyteller; now you hear it from them */
function oldPair(){const L=lives();if(flags.has('ho_au1')&&!L.au){L.au=1;L.c=L.c.filter(c=>!['alva','ubbe'].some(id=>c.a===id||c.b===id));L.c.push({a:'alva',b:'ubbe',s:flags.has('ho_au2')?3:2,k:flags.has('ho_au2')?3:2,d:W.day,arc:1});if(flags.has('ho_au3'))L.k.push({name:'Thorir',gender:'boy',f:'alva',m:'ubbe',day:W.day-thorir()*YEAR,hk:1})}}
const arcFree=()=>['alva','ubbe'].every(id=>{const c=pairOf(id);return !c||c.arc})&&!heroTie('alva')&&!heroTie('ubbe');
function arcLife(f){const L=lives(),t={ho_au1:'courting',ho_au2:'wed',ho_au3:'newborn'}[f];if(f==='ho_au1'){L.au=1;for(const id of['alva','ubbe']){const c=pairOf(id);if(c)part(c,1)}L.c.push({a:'alva',b:'ubbe',s:2,d:W.day,arc:1})}const c=pairOf('alva');if(f==='ho_au2'&&c){c.s=3;c.d=W.day}if(f==='ho_au3')L.k.push({name:'Thorir',gender:'boy',f:'alva',m:'ubbe',day:W.day,hk:0});bothTell('alva','ubbe',t,f==='ho_au3'?{k:'Thorir'}:{})}
/* ---- words ---- */
const lwords=(t,id,o,k)=>{const f=(w,l)=>({he:w?'she':'he',him:w?'her':'him',his:w?'her':'his'})[l],C=x=>x[0].toUpperCase()+x.slice(1),a=k?Math.floor((W.day-k.day)/YEAR):0;
 return t.replace(/\{(p|o|k)\.(\w+)\}/g,(z,w,y)=>{const l=y.toLowerCase(),r=f(w==='k'?k&&k.gender==='girl':isW(w==='p'?id:o),l);return y===l?r:C(r)}).replace(/\{n\}/g,first(id)).replace(/\{o\}/g,o?first(o):'').replace(/\{child\}/g,k?k.name:'').replace(/\{kid\}/g,k&&k.gender==='girl'?'daughter':'son').replace(/\{age\}/g,ageWord(Math.max(1,a)))};
const G3={warm:'soft',shy:'soft',gruff:'hard',proud:'hard',merry:'light',odd:'light'},natural=id=>RE.who[id]&&LF.T.in_love[RE.who[id][0]]?RE.who[id][0]:'warm';
function lifeText(id,key,o,k){const au=/^(alva|ubbe)$/.test(id)&&/^(alva|ubbe)$/.test(o)&&LF.au[key];if(au&&!(k&&k.name!=='Thorir'))return au[id==='ubbe'?0:1];const my=(LF.own[id]||{})[key],P_=my&&my.length?my:LF.T[key]?LF.T[key][natural(id)]:LF.B[key][G3[natural(id)]];return lwords(pick('lf_'+(my?id:natural(id))+key,P_),id,o,k)}
/* ---- what the hero gets to know ---- */
const lsay=(t,x,e,id,o,k,c)=>({t:lwords(t,id,o,k),k:'talk',...c,win:{text:lwords(x,id,o,k),effects:e||{},next:'more'}});
const reactTo=(kind,id,o,k)=>LF.say[kind].map(([t,x],i)=>lsay(t,x,{people:[{id,bond:4+i}]},id,o,k));
/* the hero has understood it, or somebody hears it from the hero */
function lifeDo(e){const x=lives().p.find(x=>x.f===e.f);if(x)x[e.k]=W.day}
const lmon=x=>(W.day-x.day)/30;
function lifeTalk(id,peek){const L=lives(),b=W.bond[id]||0,along_=comp()===id,B=BLOOD[H.folk];
 for(const x of L.p){const n=W.day-x.day,mo=lmon(x),s=x.s,set=f=>{if(!peek)f()};
  if(x.f===id){const o=x.m;
   if(!x.hk){
    if(x.kf&&(confides(id)||b>=40&&mo>=3))return peek?'tell':(x.hk=W.day,{o,text:lifeText(id,'tells_friend',o),L:reactTo('good',id,o)});
    if(mo>=5&&!confides(id))return peek?'':(x.hk=W.day,s.belly=1,seenAt(id,'belly',o));if(mo>=5)return peek?'':(x.hk=W.day,s.belly=1,{o,text:lifeText(id,mo>=8?'heavy':'belly',o),L:reactTo('good',id,o)});
    /* the blood of the hero's folk needs no dice */
    if(B&&n>=(B[0]===1?12:40))return peek?'':(x.hk=W.day,{o:null,text:lwords(B[2].replace(/\{partner\./g,'{p.'),id,o)+`\n\nYou know what it means. ${first(id)} has not said a word about it, and it is not your news to tell.`,L:[lsay('Ask {p.him} gently how {p.he} is feeling','"Tired,\" says {n}. \"And hungry. And I got angry with a door.\" {p.He} looks at you for a while. "Why are you smiling like that?" "I am not smiling," you say.',{people:[{id,bond:4}],xp:10},id,o),lsay('Carry something heavy for {p.him}, and say nothing','You take the heaviest thing that {n} is carrying, and talk about the weather. {p.He} looks surprised, and then grateful.',{people:[{id,bond:5}]},id,o,null,{k:'do'})]});
    if(n>=40&&(!s.sign||W.day-s.sign>=15))return peek?'':(s.sign=W.day,{o:null,text:lifeText(id,'sign',o),L:[{...lsay('Think about what you are seeing','Sick, tired, and hungry for strange things. You have seen this before. You do not say it out loud, because it is hers to tell. But you move the bench closer, so that {n} can sit down.',{xp:10,life:{f:id,k:'hk'}},id,o),k:'exp',roll:{stat:'WIS',dc:11},lose:{text:lwords('You think as hard as you can. "You ought to eat less onion," you say. {n} looks at you as if you had said something in Greek.',id,o),effects:{},next:'more'}},lsay('Fetch {p.him} some water','{n} drinks it all without stopping, and gives you back the cup. "You are kind," {p.he} says. "Do not tell anybody that I was tired."',{people:[{id,bond:5}]},id,o,null,{k:'do'}),...askDenies(id).map(c=>({...c,win:{...c.win,next:'more'}}))]})
   }else{
    if(x.kf&&!x.km&&!s.nt&&W.day>x.hk)return peek?'tell':(s.nt=1,{o,text:lifeText(id,'not_told',o),L:[lsay('Say that {o} would want to hear it from {p.him}','"I know," says {n}. {p.He} gets up, brushes {p.his} clothes, and takes a deep breath. "Now," {p.he} says. "Before I get hungry again." You see {p.him} walk away with long steps, straight to {o}.',{people:[{id,bond:5}],xp:10,life:{f:id,k:'km'}},id,o),lsay('Say that {p.he} must take the time {p.he} needs','{n} lets {p.his} shoulders sink. "Thank you," {p.he} says. "Everything goes so fast now, apart from me."',{people:[{id,bond:6}]},id,o)]});
    if(x.kf)for(const[k,m0]of[['heavy',8],['kick',6],['belly',5]])if(mo>=m0){if(s[k])break;return peek?'tell':(s[k]=1,{o,text:lifeText(id,k,o),L:reactTo('good',id,o).slice(0,1)})}}
  }else if(x.m===id){const o=x.f;
   if(x.km&&!s.fk&&confides(id)&&W.day>=x.km){return peek?'tell':(s.fk=1,(k0=>{x.hk=x.hk||W.day;return{o,text:lifeText(id,'father_by_other',o)+(k0?'\n\nYou do your very best to look surprised.':''),L:reactTo('good',id,o)}})(x.hk))}
   if(!x.km&&x.hk&&!s.dn&&W.day>x.hk&&lmon(x)>=2)return peek?'':(s.dn=1,{o,text:lifeText(id,'does_not_know',o),L:[lsay('Say nothing. It is not your news','You talk about the weather. You talk about it for much longer than the weather deserves. "You are strange today," says {n}.',{xp:10},id,o),lsay('Ask when he last took a proper look at {o}','"What do you mean?" says {n}. You only look at {p.him}. It takes a while. You can see it travel through {p.his} whole head, from one side to the other. Then {p.he} drops what {p.he} is holding, and runs.',{xp:10,people:[{id,bond:5},{id:o,bond:-3}],life:{f:o,k:'km'}},id,o)]})}}
 let N=L.n[id]||[];if(N.some(y=>y.t==='hooked'))N=L.n[id]=N.map(y=>y.t==='hooked'?{...y,t:'glance'}:y);if(!N.length)return peek?'':null;if(peek)return !/glance|made_up/.test(N[0].t)&&confides(id)?'tell':'';const x=N.shift(),o=x.o;if(!N.length)delete L.n[id];if(!/wed|newborn/.test(x.t)&&L.n[o])L.n[o]=L.n[o].filter(y=>!(y.t===x.t&&y.o===id));
 const c=L.c.find(c=>same(id,o,c)),k=x.k?L.k.find(k=>k.name===x.k):null;if(c&&/in_love|courting|wed|newborn/.test(x.t))c.k=Math.max(c.k||0,{in_love:1,courting:2,wed:3,newborn:c.s}[x.t]);if(c&&x.t==='quarrel')c.mu=W.day+6+Math.floor(Math.random()*12);if(x.t==='wed'&&!x.log&&!(c&&c.log)){if(c)c.log=1;logIt(`${first(id)} and ${first(o)} are married.`)}if(k&&!k.hk){k.hk=1;logIt(`${first(k.f)} and ${first(k.m)} have a ${k.gender==='girl'?'daughter':'son'}, ${k.name}, with ${hairWord(seenHair(k))} hair.`)}
 const old=k&&W.day-k.day>=YEAR+90,arc_=c&&c.arc;if(/glance|made_up/.test(x.t)||!confides(id)&&!arc_)return seenAt(id,old?'grown':x.t,o,k);return{o,text:lifeText(id,old?'grown':x.t,o,k),L:reactTo(/quarrel|over/.test(x.t)?'bad':k?'kid':'good',id,o,k).slice(0,old?1:2)}}
/* once a day you can ask about the one they love, and about their child */
function lifeAsk(id){const L=lives(),c=L.c.find(c=>(c.a===id||c.b===id)&&c.k>1),K=L.k.filter(k=>(k.f===id||k.m===id)&&k.hk),o=c?mateOf(c,id):'',O=[];if(W.did['lf_'+id]===W.day)return O;
 if(c)O.push(lsay('Ask about {o}',pick('lf_ask',LF.ask),{did:'lf_'+id,people:[{id,bond:2}]},id,o));
 if(K.length){const k=K[W.day%K.length],a=(W.day-k.day)/YEAR,p=k.f===id?k.m:k.f;if(a<18)O.push(lsay('Ask about little {child}'.replace(a<6?'':'little ',''),pick('lf_kid'+(a<2?0:a<10?1:2),LF.kid[a<2?0:a<10?1:2]),{did:'lf_'+id,people:[{id,bond:2}]},id,p,k))}return O}
/* a companion tells it by the fire in the evening */
function compTells(){const id=comp();if(!id)return null;const z=snap(),t=lifeTalk(id);if(!t)return null;return[{id:'life_'+id,title:'By the Fire with '+first(id),at:'home',where:['farm'],needs:{},cast:[person(id),...(t.o?[person(t.o)]:[])],start:'a',steps:{a:{text:(t.seen?`You sit by the fire with ${first(id)}, and think of something that you saw a little while ago.\n\n`:'')+t.text,pic:'p1_1',day:W.part!==2,fx:'fire',choices:t.L.map(c=>({...c,win:{...c.win,next:undefined},...(c.lose?{lose:{...c.lose,next:undefined}}:{})}))}}},z]}
/* only what the hero has been told, or has understood */
function lifeTie(id){const L=lives(),c=L.c.find(c=>(c.a===id||c.b===id)&&c.k),x=L.p.find(x=>x.f===id&&x.hk),K=L.k.filter(k=>(k.f===id||k.m===id)&&k.hk);return[c&&(c.k===1?c.a===id?'in love with '+first(c.b):'':(c.k===3?'married to ':'together with ')+first(mateOf(c,id))),x&&'expecting a child',K.length&&(K[0].f===id?'mother of ':'father of ')+K.map(k=>k.name).join(', ').replace(/, ([^,]*)$/,' and $1')].filter(Boolean).join(', ')}
const lifeHint=id=>lifeTalk(id,1)||taleTalk(id,1)||/help|j|ask/.test(bygdTalk(id,1)||'')?'Has something to tell you':'';
/* scenes and talks that lead to a love story with somebody who belongs with another */
const COURT=new Map(),courtsOf=s=>{if(!COURT.has(s)){const O=s.steps?outs(s,1):[s],r=new Set();for(const o of O)if(o&&o.effects){for(const f of o.effects.flags||[]){const y=/^ho_with_(\w+)$/.exec(f)||/^ho_(\w+)_love$/.exec(f);if(y)r.add(y[1])}if(o.effects.intimacy)r.add(o.effects.intimacy)}COURT.set(s,[...r])}return COURT.get(s)},heldIn=s=>courtsOf(s).find(id=>HP.town.talks[id]&&held(id));
