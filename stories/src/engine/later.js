/* ready for parts 6 to 12 of chatgpt_bygd.md (Mawk 02.01.2027): grown children, the small stories in the village, and work for every trade. Texts: later_src.py -> later.json.
   What is not written yet does not show anywhere */
const LT=@@LATERDATA@@;const KD=()=>LT.kid;
/* ======== work for the trade of the hero, once a day ======== */
const partOk=p=>p==='any'||(p==='evening')===(W.part===2),jobAt=at=>flags.has('ho_start_done')&&LT.jobs.find(j=>j.class===H.cls&&j.at===at&&partOk(j.part))||null;
const PAY={food:[3,1],silver:[4,1],hp:[8,2],friends:[4,1]};
function jobEff(j,ok){const n=PAY[j.pay][ok?0:1],e={xp:ok?10:4,did:'job',tick:'jobs'};if(j.pay==='friends')e.people=[].concat(j.who).map(id=>({id,bond:n}));else{e[j.pay]=n;if(ok)e.people=[].concat(j.who).slice(0,2).map(id=>({id,bond:1}))}return e}
function job(at){const j=jobAt(at);if(!j||W.did.job===W.day)return;const p=placeOf(at),w=[].concat(j.who).filter(id=>person(id));
 scene({id:'job',title:j.l,at,where:['village'],needs:{},cast:w.map(person),start:'a',steps:{a:{text:`You are a ${H.cls.toLowerCase().replace(/ \(.*/,'')}, and there is work for you here today.`,pic:p[2],day:W.part!==2,choices:[{...ch('Begin',fewest('jg'+j.class,j.good),jobEff(j,1),'do',{stat:j.stat,dc:11}),lose:{text:fewest('jp'+j.class,j.poor),effects:jobEff(j,0)}},{t:'Do something else today',k:'adv',bye:1}]}}})}
/* the big scene of a trade comes when the hero has worked three days */
const jobShut=s=>!!s.cls&&(s.cls!==H.cls||(W.did.jobs||0)<3);
/* ======== the small stories, while the hero lives in Alder Bay ======== */
const TLF=new Set(),TLP={};/* their flags, which are saved with the journey, and their people */
for(const p of P)if(/^(folktales|everyday|love|firstmeetings|manylovers)$/.test(p.pack))for(const s of p.scenes){TLF.add(s.id+'_done');s.cast.forEach(c=>{if(!TLP[c.id])TLP[c.id]=c});for(const f of[...s.needs.flags||[],...s.needs.not_flags||[]])TLF.add(f);for(const st of Object.values(s.steps))for(const c of st.choices||[])for(const r of[c.win,c.lose])if(r)for(const f of r.effects.flags||[])TLF.add(f)}
const tlScene=id=>{for(const p of P){const s=p.scenes.find(s=>s.id===id);if(s)return s}},tlPerson=id=>{const c=TLP[id];return c&&{...c,name:c.name||c.names[gen(id)],names:undefined,gender:c.names?gen(id):c.gender}};
const ta=()=>W.ta||(W.ta={o:[],d:W.day,say:[]});
/* somebody from the stories who also lives by the bay or at Reed Lake is the same person there */
function tlReal(id){if(HP.town.talks[id])return id;if(!HP.town.talks[id+'_w'])return'';meant(id+'_w');return id+'_'+W.mg[id]}
const tlState={lover:()=>true,child:()=>(W.kids||[]).some(k=>!gone(k)&&kage(k)<18),grown_child:()=>(W.kids||[]).some(k=>kage(k)>=18),married:()=>true};/* lover and married belong to the story itself: its flags say who */
function tlCan(x){const s=tlScene(x.scene),n=s.needs,tkn=taken();if(flags.has(s.id+'_done')||!(n.flags||[]).every(f=>flags.has(f))||(n.not_flags||[]).some(f=>flags.has(f))||heroAge()<(n.min_age||18)||!(n.state||[]).every(q=>!tlState[q]||tlState[q]()))return false;
 if(n.hero&&(n.hero==='mother')!==heroW())return false;if(s.season&&s.season.length&&!s.season.includes('any')&&!s.season.includes(W.season))return false;if(x.who&&!HP.town.talks[x.who])return false;
 return!x.love||!tkn||flags.has('ho_open_'+tkn)||s.cast.some(c=>tlReal(c.id)===tkn)}
/* at most two stand open, and there are six days between them */
function tlDay(){if(TPK.test(W.jpk||''))return pkFill();const T=ta(),day=W.day;if(!LT.tales.length||day<8||day-T.d<6)return;T.o=T.o.filter(id=>tlCan(LT.tales.find(x=>x.scene===id)||{scene:id}));if(T.o.length>1)return;const L=LT.tales.filter(x=>!T.o.includes(x.scene)&&tlCan(x));if(L.length){T.o.push(L[hash_(day+H.name)%L.length].scene);T.d=day}}
const taleDoors=at=>!LT.tales.length&&!W.jpk||!W.ta?[]:W.ta.o.map(taleOf).filter(x=>x&&x.at===at&&tlCan(x)).map(x=>({s:tale(x),l:x.label,w:x.who,k:'talk',why:partOk(x.part)?'':x.part==='evening'?'Only in the evening. Wait for it at your camp':'Only in the daytime. Take a long rest first'}));
function tale(x){let s=tlScene(x.scene);if(x.fix.length){let t=JSON.stringify(s);for(const[a,b]of x.fix)t=t.split(JSON.stringify(a).slice(1,-1)).join(JSON.stringify(b).slice(1,-1));s=JSON.parse(t)}
 const cast=s.cast.map(c=>{const r=tlReal(c.id);return r?{...person(r),id:c.id,real:r,fixed:1}:c});if(x.who&&!cast.some(c=>c.id===x.who||c.real===x.who))cast.push({...person(x.who),fixed:1});
 return{...s,cast,tale:x,at:x.at,lead:x.way_in,leadPic:placeOf(x.at)[2],repeat:true}}
/* the end: how it went with people, the way home, and somebody who will talk about it in three to fifteen days */
function taleEnd(r){const x=S.tale,pv=hist[hist.length-1].w;epi=smallEnd(r.quiet)||'okay';const T=ta();flags.add(S.id+'_done');T.o=T.o.filter(id=>id!==S.id);T.d=W.day;T.say=T.say.filter(y=>y.s!==S.id);if(!x.way)T.say.push({s:S.id,e:epi,d:W.day+3+hash_(S.id+W.day)%13});logIt(`${S.title}. ${epi==='good'?'It went well.':epi==='bad'?'It did not go well.':'It went neither well nor badly.'}`);
 taleLove();if(TPK.test(W.jpk||''))pkFill();const a=S.ends&&S.ends[epi]?say(S.ends[epi],{my:'How it went afterwards',pv}):[];pic=placeOf('home')[2];return[...a,...say(x.way_home,{my:a.length?null:'On the way home',pv:null})]}
const TLA={good:[['Tell them how it really was','You tell it from the beginning, and you leave out the part where you fell over. "You fell over, too," says {n}. It seems that this part came home before you did.'],['Say that you had good help','"Hm," says {n}, and looks pleased on behalf of everybody who helped. By the evening there are four more of them than there were at the time.']],
okay:[['Say that you did what you could','"Most people don\'t do that much," says {n}, and moves over on the bench so that you can sit down.'],['Ask what {p.he} would have done','{n} thinks about it for a long time. "Shouted," {p.he} says in the end. "And then run." You both think about that, and feel a bit better.']],
bad:[['Say that you have thought about it every night','{n} doesn\'t say that it was nothing. {p.He} sits down beside you instead, and {p.he} stays until you have finished being quiet.'],['Say that you would rather not talk about it','"Then we talk about the weather," says {n}. It is a very ordinary weather. You go through it thoroughly.']]};
/* what somebody in the village has heard */
function taleTalk(id,peek){const T=W&&W.ta;if(!T||!LT.tales.length)return null;const y=T.say.find(y=>y.d<=W.day&&((LT.tales.find(x=>x.scene===y.s)||{after:{}}).after[y.e]||{}).who===id);if(!y)return null;if(peek)return'tale';T.say=T.say.filter(z=>z!==y);return{o:null,text:lwords(LT.tales.find(x=>x.scene===y.s).after[y.e].text,id),L:TLA[y.e].map(([t,x],i)=>lsay(t,x,{people:[{id,bond:2+i}]},id))}}
/* ======== grown children ======== */
const KDY=18*YEAR,isKid=id=>/^kid\d+$/.test(id),kidOf=id=>(W.kids||[])[+id.slice(3)],adult=k=>k&&kage(k)>=18&&!gone(k),KTR={bold:['sea','ship'],kind:['healer','sheep'],clever:['healer','ship'],funny:['hall','song'],stubborn:['smith','farm'],quiet:['song','sheep']},
 KAT={smith:'well',ship:'harbour',sea:'harbour',sheep:'pasture',farm:'pasture',hall:'hall',healer:'well',song:'hall'},KIS={smith:'a smith',ship:'a shipbuilder',sea:'a sailor',sheep:'a shepherd',farm:'a farmer',hall:'the one who runs the hall',healer:'a healer',song:'a skald'},KST={bold:'STR',kind:'WIS',clever:'INT',funny:'CHA',stubborn:'CON',quiet:'DEX'};
const kh=k=>hash_(k.name+k.day),kAlone=k=>kh(k)%5===0,kSame=k=>kh(k)%7===1,kTrade=k=>{const t=top2(k)[0],h=kh(k),busy=(W.kids||[]).map(x=>x.ow&&x.ow.tr);return[...KTR[t],...Object.keys(KAT)].slice(h%2).find(x=>!busy.includes(x))||KTR[t][h%2]};
/* the sweetheart of a child: grown up, from another farm, and never anybody we know */
function kMate(k){const g=(k.gender==='girl')===kSame(k)?'girl':'boy',L=babyNames(g==='girl');return{n:L[kh(k)%L.length],g,d:W.day-(18+kh(k)%7+Math.max(0,kage(k)-18))*YEAR-40}}
const mKid=m=>({name:m.n,gender:m.g,day:m.d,t:{kind:1},h:50,by:null});
function kCast(c,k,i,x={}){const m=x.m||(k.ow||{}).m,g=x.gc||((k.ow||{}).gc||[])[0];return c.id==='child'?{...kidCast(k,i),id:'child'}:c.id==='m'&&m?{...kidCast(mKid(m),0),id:'m'}:c.id==='gc'&&g?{...kidCast({...g,t:{kind:1}},0),id:'gc'}:{...(person(c.id)||c)}}
const kText=(t,k)=>String(t).replace(/\{child\.son\}/g,k.gender==='girl'?'daughter':'son').replace(/\{child\.man\}/g,k.gender==='girl'?'woman':'man').replace(/\{(child|m)\.himself\}/g,(z,w)=>(w==='child'?k.gender==='girl':((k.ow||{}).m||{}).g==='girl')?'herself':'himself');
const kEff=(e,i,own)=>{const o={...e};let h=0;if(o.people){h=o.people.filter(p=>p.id==='child').reduce((a,p)=>a+p.bond,0);o.people=o.people.filter(p=>!/^(child|m|gc)$/.test(p.id))}delete o.child;o.kid={i,h:h||0,own};return o};
/* a small piece of writing as a scene of its own. own = what is remembered when it has been answered */
function kPiece(k,i,title,e,own,x={}){const T=t=>kText(t,k),H_={mend:7,leave:1,side:-5},R_=e.replies&&e.replies.length?e.replies:null,log=x.log&&kText(x.log,k);
 const L=R_?R_.map(r=>({...ch(T(r.t),T(r.text),{kid:{i,h:H_[r.how]??3,own},xp:15,...(log?{log}:{})},'talk'),...(r.mark!=null?{mark:r.mark,th:r.thread||'people'}:{})})):[];
 return{...mk('kin_'+own[0],title,[{id:'child'},...(x.cast||[]).map(id=>({id}))].map(c=>kCast(c,k,i,x)),T(e.text||e),L,{pic:x.pic||'p1_1',...(R_?{}:{auto:{kid:{i,h:4,own},xp:10,...(log?{log}:{})}})}),ev:1,kid_:k.name}}
function kScene(k,i,id,own,x={}){const s=KD().scenes.find(s=>s.id===id);let t=JSON.stringify(s.steps);t=kText(t,k);const steps=JSON.parse(t),z={...s,ev:1,kid_:k.name,cast:s.cast.map(c=>({...kCast(c,k,i,x),fixed:1})),steps,at:'home',needs:{}};if(!z.cast.some(c=>c.id==='child'))z.cast.push({...kCast({id:'child'},k,i),fixed:1});
 if(x.m&&!z.cast.some(c=>c.id==='m'))z.cast.push({...kCast({id:'m'},k,i,x),fixed:1});
 for(const st of Object.values(steps))for(const c of st.choices||[])for(const r of['win','lose'])if(c[r]){const last=!c[r].next;c[r]={...c[r],effects:{...kEff(c[r].effects||{},i,last?own:null),...(last&&x.log?{log:kText(x.log,k)}:{})}}}
 return z}
/* the life of a grown child, one thing at a time. Nothing is remembered before the player has answered, so that it can wait in a save */
function ownNext(k,i){const K=KD(),o=k.ow||{},t=W.day-k.day-KDY,d=W.day,T=top2(k)[0],n=k.name,tr=K.trades[o.tr],V=K.love[T],sc=id=>K.scenes.some(s=>s.id===id)&&!flags.has(id+'_done'),P_={smith:'p3_3',ship:'p4_3',sea:'p3_2',sheep:'p1_4',farm:'p1_2',hall:'p3_4',healer:'p1_1',song:'p2_1'};
 if(!(k.m||{})[18]&&kage(k)<21)return null;/* first the chair */
 if(tr===undefined&&t>=20){const w=kTrade(k);if(K.trades[w])return kPiece(k,i,'What '+n+' Wants to Do',K.trades[w].choose,['tr',w],{log:`${n} wants to become ${KIS[w]}.`})}
 if(tr){if(!o.lr&&d-o.trd>=150)return kPiece(k,i,n+' Is Learning',tr.learn,['lr',d],{pic:P_[o.tr]});if(o.lr&&!o.ms&&d-o.lr>=700)return kPiece(k,i,'Something '+n+' Has Made',tr.master,['ms',d],{pic:P_[o.tr],log:`${n} is ${KIS[o.tr]} now, and a good one.`})}
 if(t>=400&&sc('ho_kid_wrong'))return kScene(k,i,'ho_kid_wrong',['did','ho_kid_wrong']);if(t>=700&&sc('ho_kid_quarrel'))return kScene(k,i,'ho_kid_quarrel',['did','ho_kid_quarrel']);if(t>=900&&o.lr&&sc('ho_kid_proud'))return kScene(k,i,'ho_kid_proud',['did','ho_kid_proud']);
 if(t>=1100&&/^(sea|ship)$/.test(o.tr)&&sc('ho_kid_home'))return kScene(k,i,'ho_kid_home',['did','ho_kid_home']);
 if(!V)return null;
 if(kAlone(k))return t>=1500&&!o.al&&sc('ho_kid_alone')?kScene(k,i,'ho_kid_alone',['al',d],{log:`${n} does not want to marry, and is happy like that.`}):null;
 const m=o.m,a=d-(o.ld||0);if(!m){if(t>=300+kh(k)%700&&d>=(o.no||0)){const z=kMate(k);return kPiece(k,i,'Something about '+n,V.sign,['m',z],{m:z,cast:['m']})}return null}
 const z={m,cast:['m']},w={m};
 if(o.ls===1&&a>=25)return kPiece(k,i,n+' Has Something to Tell You',V.tells,['ls',2],z);
 if(o.ls===2&&kh(k)%4===0&&!o.hb&&a>=90)return kPiece(k,i,n+' Comes Home Early',V.heart,['end',d],z);
 if(o.ls===2&&a>=200)return kPiece(k,i,'A Question from '+n,V.asks,['ls',3],z);
 if(o.ls===3&&a>=20)return kScene(k,i,'ho_kid_wedding',['ls',4],{...w,log:`${n} was married to ${m.n}.`});
 if(o.ls===4&&a>=150)return kScene(k,i,'ho_kid_house',['ls',5],{...w,log:`${n} and ${m.n} moved into a house of their own.`});
 if(o.ls===5&&a>=300&&!(o.gc||[]).length){const g=kGrand(k);return kScene(k,i,'ho_kid_first',['gc',g],{...w,gc:g,log:`${g.name} came into the family. You have a grandchild.`})}
 return null}
/* two of the same kind take in a child who needs a home */
function kGrand(k){const m=k.ow.m,f=m.g===k.gender,g=kh(k)%2^((k.ow.gc||[]).length%2)?'girl':'boy',L=babyNames(g==='girl');return{name:L[(kh(k)+7)%L.length],gender:g,day:W.day-(f?300:0),f:f?1:0}}
function ownEvent(){if(!KD()||!W.kids||W.day-(W.owd??-99)<20)return null;for(const[i,k]of W.kids.entries())if(adult(k)){const e=ownNext(k,i);if(e)return e}return null}
/* what is remembered: [key, value] */
function ownDo(i,[a,v]){const k=W.kids[i],o=k.ow||(k.ow={});W.owd=W.day;if(a==='tr'){o.tr=v;o.trd=W.day}else if(a==='did')flags.add(v+'_done');else if(a==='m'){o.m=v;o.ls=1;o.ld=W.day}else if(a==='end'){delete o.m;o.ls=0;o.hb=1;o.no=W.day+240}else if(a==='gc'){(o.gc=o.gc||[]).push(v);o.gd=W.day}else{o[a]=v;if(a==='ls')o.ld=W.day;if(a==='al')flags.add('ho_kid_alone_done')}kinSync()}
/* more grandchildren come quietly, at most three in each house */
function ownDay(){if(!KD())return;for(const k of W.kids||[]){const o=k.ow;if(o&&o.gc&&o.gc.length&&o.gc.length<1+kh(k)%3&&W.day-o.gd>=900&&W.day%30===0){const g=kGrand(k);o.gc.push(g);o.gd=W.day;logIt(`${g.name} came into the family. ${k.name} and ${o.m.n} have ${o.gc.length} children now.`)}}if(W.day%10===0)kinSync()}
const grands=()=>KD()?(W.kids||[]).flatMap((k,i)=>((k.ow||{}).gc||[]).map((g,j)=>({g,k,i,j}))).filter(x=>kage(x.g)<13):[];
function grandDay(n){const x=grands()[n];if(!x||!KD().grand.baby)return;const a=kage(x.g),b=a<3?'baby':a<7?'small':'big',T=t=>kText(t,x.k);W.did['gc'+x.i+'_'+x.j]=W.day;scene(mk('grand','A Day with '+x.g.name,[{id:'child'},{id:'gc'}].map(c=>kCast(c,x.k,x.i,{gc:x.g})),T(fewest('gr'+b,KD().grand[b])),[],{pic:x.j%2?'p1_2':'p1_1',auto:{kid:{i:x.i,h:2},xp:10}}))}
/* a grown child can come along, like other friends */
function kinPT(k){const p=KD().party[top2(k)[0]],T=t=>kText(t,k).replace(/\{child\.(\w+)\}/g,(z,w)=>{const g=k.gender==='girl',W_={name:k.name,he:g?'she':'he',him:g?'her':'him',his:g?'her':'his',He:g?'She':'He',Him:g?'Her':'Him',His:g?'Her':'His'};return W_[w]||z}),r=p.road.map(T);return{kin:1,stats:top2(k).map(t=>KST[t]),good:top2(k).join(' and '),yes:T(p.yes),bye:T(p.bye),road:r,win:p.win.map(T),lose:p.fail.map(T),kinds:{old:r[0],danger:T(p.danger),people:T(p.people),water:r[1%r.length],work:r[2%r.length],kin:T(p.people)}}}
function kinSync(){for(const id in PT.who)if(PT.who[id].kin)delete PT.who[id];if(!W)return;for(const id in W.bond)if(isKid(id))delete W.bond[id];if(KD()&&KD().party.bold)(W.kids||[]).forEach((k,i)=>{if(adult(k)){PT.who['kid'+i]=kinPT(k);W.bond['kid'+i]=Math.max(15,k.h)}})}
/* meeting a child at work, or talking on the road */
const kinAt=at=>KD()?(W.kids||[]).map((k,i)=>({k,i})).filter(({k,i})=>adult(k)&&k.ow&&k.ow.lr&&KAT[k.ow.tr]===at&&W.part!==2&&comp()!=='kid'+i):[];
function kinTalk(id,at,meet){const i=+id.slice(3),k=W.kids[i],t=meet?fewest('km'+k.ow.tr,KD().trades[k.ow.tr].meet):fewest('kr'+top2(k)[0],PT.who[id].road),one=W.did['kt'+i]!==W.day;W.did['kt'+i]=W.day;scene(mk('kin_talk',k.name,[kCast({id:'child'},k,i)],kText(t,k),[],{pic:placeOf(at||'home')[2],auto:one?{kid:{i,h:2},xp:3}:{}}))}
const kinLine=k=>{const o=k.ow;if(!o)return'';return[o.tr&&(o.ms?'Is ':'Is learning to be ')+KIS[o.tr],o.ls>=4?(o.ls>4?'lives with ':'married to ')+o.m.n+(o.ls>4?' in a house nearby':''):o.ls>=2?'is together with '+o.m.n:''].filter(Boolean).join(', ')};
/* there must be time enough to see them grow: twenty years become thirty-five when there is a child */
const kinYears=()=>KD()&&(W.kids||[]).length?35*YEAR:0;
if(HP)kinSync();
