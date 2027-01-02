/* friendship and quarrels in Alder Bay (Mawk 02.01.2027, ideas A, C and E). Texts: bygd_src.py -> bygd.json
   W.bf = pairs of villagers {a, b, s: 'friends' or 'cold', d: since, show: what the hero has not seen yet, asked, mu: the day it is mended, qr: one of the nine quarrels}
   W.tl = who the hero has talked to lately. Friendship only: never children, gods, magic beings, animals, or the one the hero is together with */
const BG=@@BYGDDATA@@;Object.assign(PT.kind,BG.kind);
const QR={hroar:['hroar','njal'],grelod:['grelod','yusuf'],torgrim:['torgrim','hallgerd'],jorunn:['jorunn','vigdis'],ormhild:['ormhild','gunnvor'],thorolf:['thorolf','groa'],finn:['finn','torfi'],geir:['geir','arnkel'],bergny:['bergny','grelod']};
/* ---- not everything at once: at most three of the new stories stand open, and there are three days between them ---- */
const BGO=['w_threepaces_ask','qr_finn_1','fr_ubbe','w_softiron_ask','qr_grelod_1','fr_njal','w_peapods_ask','qr_jorunn_1','fr_bodvar','w_doorhand_ask','qr_hroar_1','fr_drifa','w_woodonion_ask','qr_ormhild_1','fr_solva','w_cartchain_ask','qr_bergny_1','fr_skorri','w_borrowedcall_ask','qr_torgrim_1','fr_sigrun','w_twolights_ask','qr_thorolf_1','fr_halla','qr_geir_1'].map(x=>'ho_'+x);
const bgEnd=id=>id.replace(/_ask$|_1$/,'')+'_done',bgBusy=id=>!flags.has(bgEnd(id));
const bgCan=s=>{const n=s.needs;return n.flags.every(f=>flags.has(f))&&!n.not_flags.some(f=>flags.has(f))&&!(n.warm&&W.season==='winter')&&Object.keys(n.bond||{}).every(k=>(W.bond[k]||0)>=n.bond[k])};
function bgDay(){const o=W.bo||(W.bo=[]);if(W.day<4||W.day-(W.bod||0)<3||o.filter(bgBusy).length>=3)return;const s=BGO.filter(id=>!o.includes(id)).map(id=>HP.scenes.find(s=>s.id===id)).find(bgCan);if(s){o.push(s.id);W.bod=W.day}}
const bgShut=s=>BGO.includes(s.id)&&!(W.bo||[]).includes(s.id);
/* ---- friendships between others ---- */
const bfs=()=>W.bf||(W.bf=[]),bfWho=id=>!NEVER.includes(id)&&!!HP.town.talks[id]&&grown(person(id))&&!isAni(id)&&!isGod(id)&&!isBeing(id)&&inTown(id)&&taken()!==id&&!lovers().includes(id);
const bfFree=(a,b)=>!bfs().some(f=>same(f.a,f.b,{a,b}))&&!lives().c.some(c=>same(c.a,c.b,{a,b}))&&!Object.values(QR).some(([x,y])=>same(x,y,{a,b}));
function bfDay(){const L=bfs(),R=Math.random,d=W.day;
 for(const k in QR)if(flags.has('ho_qr_'+k+'_apart')&&!L.some(f=>f.qr===k))L.push({a:QR[k][0],b:QR[k][1],s:'cold',d,qr:k,asked:d});
 W.bf=L.filter(f=>f.qr||bfWho(f.a)&&bfWho(f.b)&&!lives().c.some(c=>same(c.a,c.b,f)));
 if(d>6&&W.bf.length<8&&R()<1/14){const A=Object.keys(HP.town.talks).filter(bfWho),a=anyOf(A),B=A.filter(b=>b!==a&&bfFree(a,b));if(B.length)W.bf.push({a,b:anyOf(B),s:'friends',d,show:'friends'})}
 for(const f of W.bf){const n=d-f.d;if(f.mu&&d>=f.mu){delete f.mu;f.s='friends';f.d=d;f.show='made_up';bfQr(f)}else if(f.s==='friends'&&!f.show&&!f.qr&&n>25&&R()<1/70)Object.assign(f,{s:'cold',d,show:'cold',asked:0});else if(f.s==='cold'&&!f.qr&&!f.mu&&n>60&&R()<1/60)f.mu=d+1}}
/* one of the nine quarrels is mended after all */
function bfQr(f){const q='ho_qr_'+f.qr;if(!f.qr)return;flags.delete(q+'_apart');flags.delete('ho_bad_qr_'+f.qr);flags.add(q+'_friends');logIt(`${first(f.a)} and ${first(f.b)} are friends again.`)}
const bfSay=(kind,id,o)=>{const A=BG.say[kind],n=W.bsn=(W.bsn||0)+1;return[A[n%4],A[(n+1)%4]].map(([t,x],i)=>lsay(t,x,{people:[{id,bond:2+i}]},id,o))};
const fewest=(key,L)=>{const u=W.bu||(W.bu={}),c=L.map((x,i)=>u[key+i]||0),m=Math.min(...c),J=c.map((x,i)=>x===m?i:-1).filter(i=>i>=0),i=anyOf(J);u[key+i]=m+1;return L[i]};
/* ---- the friend who feels forgotten ---- */
const metDays=(id,from)=>new Set((W.tl||[]).filter(x=>x[1]===id&&x[0]>from).map(x=>x[0])).size;
const metNow=id=>{const L=W.tl||(W.tl=[]);if(!L.some(x=>x[0]===W.day&&x[1]===id))L.push([W.day,id]);W.tl=L.filter(x=>W.day-x[0]<45)};
function forgotten(id){if(!(flags.has('ho_best_'+id)||(W.bond[id]||0)>=45)||id==='toste'||!bfWho(id)||W.day-(W.jd??-99)<40||W.day-((W.ju||{})[id]??-999)<200)return null;
 const t=(W.tl||[]).filter(x=>x[1]===id&&x[0]<W.day).pop();if(!t||W.day-t[0]<10)return null;
 const O=[...new Set((W.tl||[]).map(x=>x[1]))].filter(o=>o!==id&&bfWho(o)).map(o=>[metDays(o,t[0]),o]).sort((a,b)=>b[0]-a[0])[0];return O&&O[0]>=4?O[1]:null}
/* what somebody has to say, or what the hero sees. peek: only ask if there is something */
function bygdTalk(id,peek){if(!bfWho(id)&&!Object.values(QR).flat().includes(id))return null;
 const low=H.hp<=maxhp()/2&&flags.has('ho_best_'+id)&&BG.help[id]&&W.day-((W.bh||{})[id]??-99)>=15;
 if(low)return peek?'help':((W.bh=W.bh||{})[id]=W.day,{o:null,text:lwords(BG.help[id],id),L:BG.thanks.map(([t,x],i)=>lsay(t,x,{hp:Math.max(2,Math.ceil(maxhp()/3)),people:[{id,bond:3+i}]},id))});
 const j=forgotten(id);if(j){if(peek)return'j';W.jd=W.day;(W.ju=W.ju||{})[id]=W.day;const e=fewest('j',BG.jealous);return{o:j,text:lwords(e.text,id,j),L:e.replies.map(r=>lsay(r.t,r.text,r.how==='mend'?{people:[{id,bond:7}],xp:10}:{people:[{id,bond:r.how==='side'?-5:-2}]},id,j))}}
 if(W.day-(W.bd??-9)<2)return null;
 const F=bfs().filter(f=>f.a===id||f.b===id),s=F.find(f=>f.show);
 if(s){if(peek)return'see';const k=s.show,o=mateOf(s,id);delete s.show;s.seen=W.day;W.bd=W.day;return{o,seen:1,text:lwords(fewest(k,BG.pool[k]),id,o),L:bfSay(k,id,o)}}
 const c=F.find(f=>f.s==='cold'&&!f.mu&&(W.bond[id]||0)>=10&&W.day-(f.qr?f.asked:Math.max(f.asked||0,(f.seen||0)-22))>=25);
 if(c){if(peek)return'ask';const o=mateOf(c,id),e=fewest('a',BG.pool.ask);c.asked=W.day;W.bd=W.day;return{o,text:lwords(e.text,id,o),L:e.replies.map(r=>lsay(r.t,r.text,r.how==='mend'?{people:[{id,bond:4}],xp:10,bf:[c.a,c.b]}:r.how==='side'?{people:[{id,bond:6},{id:o,bond:-5}]}:{},id,o,null,c.qr&&r.how==='mend'?{mark:1,th:'people'}:undefined))}}
 return null}
function bfDo([a,b]){const f=bfs().find(f=>same(f.a,f.b,{a,b}));if(f)f.mu=W.day+2+Math.floor(Math.random()*5)}
/* what stands under a name in the list of people: only what the hero has seen */
const bfTie=id=>{const F=bfs().filter(f=>(f.a===id||f.b===id)&&(f.seen||f.qr)),g=s=>F.filter(f=>(f.show==='cold'?'friends':f.show==='made_up'?'cold':f.s)===s).map(f=>first(mateOf(f,id))).join(' and '),a=g('friends'),b=g('cold');return[flags.has('ho_best_'+id)?'your best friend':'',a&&'friends with '+a,b&&'not talking to '+b].filter(Boolean).join(', ')};
