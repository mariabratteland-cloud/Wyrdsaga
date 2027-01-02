/* companions for the day, and what every folk can do: gift, craft, own path. Texts come from folk_src.py (hearth5.json) and party_src.py (party.json) */
const PT=@@PARTYDATA@@,FK=HP&&HP.town.folk||{},myFolk=()=>FK[H.folk];
const comp=()=>W&&W.comp&&W.comp.d===W.day&&!(W.comp.id==='toste'&&tosteAway())?W.comp.id:null,along=()=>S&&S.comp||null,oneOf=L=>L[W.n++%L.length];
const compBon=k=>along()&&PT.who[along()].stats.includes(k)?2:0;
/* can this person come into this scene? Not if they are already in it, and never into private moments */
const joins=s=>{const id=comp();return id&&PT.kind[s.id]&&!s.talk&&!(s.adult&&isKid(id))&&!s.cast.some(c=>c.id===id||c.real===id)&&s.who!==id?id:null};
/* adds the companion and the special choices to a scene. Works on a copy */
function together(s){const id=joins(s),X=[];s={...s,steps:{...s.steps},cast:[...s.cast]};
 for(const x of PT.folk)if(x.s===s.id&&x.f.includes(H.folk))X.push([x,{req:{folk:x.f}}]);
 if(id){s.comp=id;s.cast.push(person(id));const k=Array.isArray(s.start)?null:s.start_by?null:s.start,line=PT.who[id].kinds[PT.kind[s.id]];for(const n of k?[k]:Object.keys(s.steps))s.steps[n]={...s.steps[n],text:s.steps[n].text+'\n\n'+line};for(const x of PT.with)if(x.s===s.id&&x.w===id)X.push([x,{with:id}])}
 /* x.as_ counts in the choices as they were written, before anything is put in front of them */
 const orig={};for(const k in s.steps)orig[k]=s.steps[k].choices;
 for(const [x,m] of X){const st=s.steps[x.k],o=orig[x.k][x.as_];s.steps[x.k]={...st,choices:[{t:x.t,k:o.k,...m,win:{...o.win,mood:undefined,text:x.x}},...st.choices]}}
 return s}
/* what the companion says after a roll, once when it goes well and once when it does not */
function cheer(w){const id=along();if(!id||S[w?'yay':'oh'])return'';S[w?'yay':'oh']=1;return'\n\n'+oneOf(PT.who[id][w?'win':'lose'])}
/* after an outing you know each other better */
function outing(){const id=S.comp;if(!id||S.paid)return;S.paid=1;W.bond[id]=Math.min(100,(W.bond[id]||0)+3);const f='ho_out_'+id;if(!flags.has(f)){flags.add(f);logIt(`${first(id)} came with you for the first time: ${S.title}.`)}}
/* asking somebody to come */
function askAlong(id){const c=PT.who[id],b=W.bond[id]||0;if(!c||b<5||comp()===id||id==='toste'&&tosteAway())return[];const n=first(id);return[{t:`Ask ${n} to come along ${isNight()?'tonight':W.part===2?'this evening':'today'}`,k:'adv',off:b<15?`Get to know ${n} better first`:'',note:`Good company: ${c.good}`,win:{text:c.yes,effects:{comp:id},next:'more'}}]}
function goodbye(){const id=comp();if(!id)return;const at=W.here||'well';W.comp=null;scene({id:'bye_'+id,title:'Until next time',at,where:['village'],needs:{},cast:[person(id)],start:'a',steps:{a:{text:PT.who[id].bye,pic:HP.town.places.find(p=>p[0]===at)[2],day:W.part!==2,auto:{},choices:[]}}})}
/* the gift of the folk: once a day, twice when your own path is walked */
const pathDone=()=>myFolk()&&flags.has('ho_f2_'+myFolk().k+'_done'),giftLeft=()=>!W||!S||S.talk||!myFolk()||trick('nat20')?0:trick('disir')?99:(pathDone()?2:1)-(W.gift&&W.gift.d===W.day?W.gift.n:0),giftFor=k=>!!myFolk()&&(myFolk().gift[1]==='any'||myFolk().gift[1].includes(k));
let armed=false;
const odds=r=>{const p=chance(r);return armed&&giftFor(r.stat)?myFolk().gift[1]==='any'?Math.round(100-(100-p)*(100-p)/100):100:p};
function useGift(){W.gift={d:W.day,n:(W.gift&&W.gift.d===W.day?W.gift.n:0)+1};armed=false}
const giftBtn=L=>{if(giftLeft()<1||!L.some(c=>c.roll&&giftFor(c.roll.stat)&&fits(c.req)))return'';const g=myFolk().gift;return`<button class="wood gift${armed?' on':''}" id="gf" aria-pressed="${armed}"><img src="img/rot/i_look.webp" alt=""><span>✨ ${armed?'Using':'Use'} your gift: ${esc(g[0])}<small>${armed?'Now choose what to do. Tap here to save it instead.':esc(g[2])+(trick('disir')?' As often as you like':' '+giftLeft()+' left today')}</small></span></button>`};
/* the craft of the folk: one thing only they can do, once a day */
const craftAt=at=>myFolk()&&myFolk().craft.at===at&&flags.has('ho_start_done')?myFolk().craft:null;
function craft(){const c=craftAt(W.here);if(!c)return;scene({id:'craft',title:c.l,at:W.here,where:['village'],needs:{},cast:[],start:'a',steps:{a:{text:c.text,pic:{well:'p1_2',harbour:'p4_3',hall:'p2_1',pasture:'p1_4',grove:'p2_2',mound:'p7_2',forest:'p5_1'}[W.here],day:W.part!==2,auto:c.e,choices:[]}}})}
/* secrets one can hear without spoiling a story */
const HEAR=['torgrim_praise','oddveig_signy','blue_lining','lost_verse','oar_count','ubbe_nights'];
function hear(L){const f=HEAR.filter(x=>!W.facts.includes(x)&&HP.town.facts[x]);if(!f.length||Math.random()<.4)return;const x=oneOf(f);W.facts.push(x);L.push(['rot/i_lore','You heard something: '+HP.town.facts[x]])}
const folkCard=()=>{const f=myFolk();return f?`<div class="fk"><p><b>✨ Gift: ${esc(f.gift[0])}.</b> ${esc(f.gift[2])} Once a day.</p><p><b>Craft: ${esc(f.craft.l)}.</b> ${esc(f.craft.s)}. Once a day.</p><p><b>Your own path:</b> ${esc(f.goal)}.</p><p class="hint">These belong to the story A Hearth of Your Own. People there also treat you differently because of your folk.</p></div>`:''};
