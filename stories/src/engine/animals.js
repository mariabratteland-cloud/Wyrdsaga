/* the magic animals (idea I, 31.12): friends who talk, help in a fight, may live at the farm, meet the hero's children and give one of them a gift. Data: animals_src.py -> hearth13.json, animals.json.
   They are never part of the background love life of the village, and those who are always animals are friends only. W.an[id] = {away: day they come home, last: day of the last journey, by: which goodbye} */
const AN=@@ANIMALDATA@@,ANIS=Object.keys(AN).filter(k=>k[0]!=='_'),isAni=id=>ANIS.includes(id),aniF=(id,x)=>flags.has('ho_'+id+'_'+x),aniO=id=>(W.an||(W.an={}))[id]||(W.an[id]={});
NEVER.push(...ANIS);ANIS.forEach(id=>OWNF.add(id));
const aniHome=id=>aniF(id,'home'),aniFriend=id=>aniF(id,'trust_done'),aniAway=id=>!!aniO(id).away,aniHere=id=>aniFriend(id)&&!aniAway(id);
/* one place at a time: at the farm when they live there (or are on a visit, every third day), otherwise a new place each day */
const aniAt=(id,at)=>{if(!isAni(id))return true;if(aniAway(id))return false;const i=ANIS.indexOf(id),L=AN[id].at;if(aniHome(id)||aniF(id,'visits')&&(W.day+i)%3===0)return at==='home';return at===L[(W.day+i)%L.length]};
/* what goes on at the farm: a gift for a child, a child and an animal together, or something small. Not every day */
const aniKids=()=>(W.kids||[]).map((k,i)=>[k,i,kage(k)]).filter(x=>!gone(x[0])&&x[2]>=2&&x[2]<18);
function aniMoment(peek){if(!W||W.day-(W.did.an_farm==null?-9:W.did.an_farm)<3)return null;const L=ANIS.filter(id=>aniHere(id)&&(aniHome(id)||aniF(id,"visits"))&&(AN[id].part==="evening")===(W.part===2));if(!L.length)return null;const id=L[Math.floor(W.day/3)%L.length],o=aniO(id),n=first(id),K=aniKids(),band=a=>a<6?0:a<12?1:2;
 const g=!o.gift&&(W.bond[id]||0)>=40&&K.filter(x=>x[2]>=4).sort((a,b)=>(a[0].gift||[]).length-(b[0].gift||[]).length)[0],kd=!g&&K.find(x=>!((o.kid||{})[band(x[2])]));
 const base={at:'home',where:['farm'],needs:{},start:'a'},step=(text,auto)=>({a:{text,pic:'p1_2',day:W.part!==2,auto,choices:[]}});
 if(g){const G=AN[id].gift;return{l:`${n} has something for ${g[0].name}`,s:'A gift',sc:()=>({...base,id:'anik_'+id,title:G.name,cast:[person(id),kidCast(g[0],g[1])],steps:step(G.text,{did:'an_farm',agift:{id,i:g[1]},people:[{id,bond:4}],kid:{i:g[1],h:6},xp:15})}),id}}
 if(kd)return{l:`${n} and ${kd[0].name} are busy with something`,s:'',sc:()=>{(o.kid||(o.kid={}))[band(kd[2])]=1;return{...base,id:'anik_'+id,title:`${n} and ${kd[0].name}`,cast:[person(id),kidCast(kd[0],kd[1])],steps:step(AN[id].kid[band(kd[2])],{did:'an_farm',people:[{id,bond:4}],kid:{i:kd[1],h:4},xp:10})}},id};
 return aniHome(id)?{l:`See what ${n} is doing`,s:'Lives with you',sc:()=>({...base,id:'anif_'+id,title:`${n} at the Farm`,cast:[person(id),person('bergny')],steps:step(lookPick('af_'+id,AN[id].farm.map(t=>({t}))).t,{did:'an_farm',people:[{id,bond:3}],xp:5})}),id}:null}
/* the gift stays with the child. A day together gives the hero +2 on two kinds of dice, as with a cat */
const aniStat=id=>AN[id].st.map(s=>STAT[s]).join(' and '),aniBon=k=>W&&W.anib&&W.anib.d===W.day&&W.anib.ids.some(id=>AN[id].st.includes(k))?2:0;
function aniGift(e,L){const k=(W.kids||[])[e.i],G=AN[e.id].gift;if(!k)return;(k.gift||(k.gift=[])).push(e.id);aniO(e.id).gift=k.name;L.push(['rot/i_family',`${k.name} has ${G.name} now`]);logIt(`${first(e.id)} gave ${k.name} a gift: ${G.name}. ${G.helps}`)}
const aniKidLine=k=>(k.gift||[]).map(id=>`. Has ${AN[id].gift.name} from ${first(id)}: a day together gives you +2 on ${aniStat(id)}`).join('');
function aniKidDay(k){if((k.gift||[]).length)W.anib={d:W.day,ids:k.gift}}
/* now and then they go on a journey, and they always come home again */
function aniNews(){for(const id of ANIS){const o=aniO(id),n=first(id);
 if(o.away){if(W.day<o.away)continue;const t=AN[id].back[o.by||0];return{ev:1,...mk('an_back_'+id,n+' Is Back',[person(id)],t,[ch('Say that you have missed '+(person(id).gender==='woman'?'her':'him'),`"I know," says ${n}. "That's why I hurried."`,{people:[{id,bond:4}],xp:10}),ch('Bring out something good to eat',`${n} eats, and you talk, and the day has begun a long time ago before either of you notices it.`,{people:[{id,bond:5}],xp:10},'do')],{pic:'p1_2'}),now:()=>{delete o.away;o.last=W.day;o.by=(o.by||0)?0:1}}}
 if(!aniF(id,'farm_done')||W.day-(o.last==null?o.last=W.day:o.last)<120||Math.random()>.03||ANIS.some(aniAway)||pregs().some(x=>carrier(x)&&mon(x)>=8))continue;const t=AN[id].bye[o.by||0];
 return{ev:1,id:'an_bye_'+id,title:n+' Is Going Away for a While',where:['farm'],needs:{},cast:[person(id)],start:'a',steps:{a:{text:t,pic:'p1_2',day:AN[id].part!=='evening',auto:{log:`${n} went on a journey.`},choices:[]}},now:()=>{o.away=W.day+20+Math.floor(Math.random()*15);o.last=W.day}}}return null}
/* trouble on the road: once a month at the most, and only when an animal is there to help. The hero can always do it alone */
const isRoad=s=>/^an_road_/.test(s.id),aniFight=(id,s)=>AN[id].fight.filter(f=>!f.at||f.at.includes(s.at)),roadPals=s=>ANIS.filter(id=>aniHere(id)&&(AN[id].part!=='evening'||W.part===2)&&aniFight(id,s).length),
 roadNow=s=>W.day-(W.did.an_road==null?-99:W.did.an_road)>=30&&W.day%3===['an_road_forest','an_road_harbour','an_road_pasture'].indexOf(s.id)&&roadPals(s).length>0;
function roadFill(s){const P=roadPals(s),r=Math.floor(W.day/3)%P.length,L=[...P.slice(r),...P.slice(0,r)].slice(0,2),st=s.steps.a,end=AN._road[s.id.slice(8)];
 return{...s,cast:L.map(person),steps:{a:{...st,choices:[...L.map(id=>({t:`Call for ${first(id)}`,k:'adv',win:{text:lookPick('fi_'+id+s.at,aniFight(id,s)).t+'\n\n'+end,effects:{xp:15,silver:3,people:[{id,bond:4}],did:'an_road'}}})),...st.choices.map(c=>({...c,win:{...c.win,effects:{...c.win.effects,did:'an_road'}},...(c.lose?{lose:{...c.lose,effects:{...c.lose.effects,did:'an_road'}}}:{})}))]}}}}
/* the list on the family page */
function aniList(){const L=ANIS.filter(aniFriend);return L.length?`<h3>Animals who are your friends</h3><ul>${L.map(id=>`<li><b>${first(id)}</b> ${aniAway(id)?'is on a journey, and will come home again':aniHome(id)?'lives with you':'comes and goes'}.${aniO(id).gift?` Gave ${esc(aniO(id).gift)} ${AN[id].gift.name}.`:''}</li>`).join('')}</ul>`:''}
