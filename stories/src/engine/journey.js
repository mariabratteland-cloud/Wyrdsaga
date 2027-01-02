/* All the other stories are journeys too, with a menu after everything that happens, as in Admired from Afar (Mawk 02.01.2027 kl. 14).
   The hero lives in Alder Bay, the stories of the pack wait out there, and life goes on when they have been told. W.jpk = which pack.
   folktales, everyday, love, firstmeetings, manylovers: through the small stories of later.js. Until parts 8 and 9 of chatgpt_bygd.md come, WAYS gives the way there and back.
   tostehunt: on the trail, a place of its own. tostegrave: in the hall and by the well */
const JO={folktales:['You live with your aunt Bergny in Alder Bay. Out there, along the shore and under the hills, are the things that old people only talk about in a low voice.','Most of these stories belong to a season of the year. When nothing is waiting, you can let time pass.'],
everyday:['You live with your aunt Bergny in Alder Bay. Nobody is going to save the world here. But there is a goose that has to go to court.','Most of these stories belong to a season of the year. When nothing is waiting, you can let time pass.'],
love:['You live with your aunt Bergny in Alder Bay. She says that there is no hurry. Then she moves one more stool up to the table.','Everybody here is a grown-up. You can say yes, no or not yet, and what you say is remembered.'],
firstmeetings:['You live with your aunt Bergny in Alder Bay. There are people out there who will turn your whole week upside down. You have not met them yet.','Everybody here is a grown-up. You can say yes, no or not yet, and what you say is remembered.'],
manylovers:['You live with your aunt Bergny in Alder Bay. Your heart has room for more than one person. So has the bench, if everybody moves up a bit.','Everybody knows about everybody else here. Some of these stories come only when you have met the people in First Meetings, or when your children are grown.'],
tostehunt:['Your grandmother sang about a man that no curse can touch. You have gone up into the mountains to find him.','Between the meetings you are on the trail. There you can look around, rest, or go home to Alder Bay for as long as you like. The trail waits for you.'],
tostegrave:['You live with your aunt Bergny in Alder Bay. Tonight there is a feast, and three armed men are looking for a singer they buried eleven years ago.','Between the meetings the village is yours. The story is not finished yet, but your life here goes on.']};
const TPK=/^(folktales|everyday|love|firstmeetings|manylovers)$/,OWN_T=()=>!!W&&/^toste(hunt|grave)$/.test(W.jpk||'');
/* more than one pack has people who belong together: who has met Birk in First Meetings can go on with Birk in Many Lovers */
const PKS={firstmeetings:['firstmeetings'],manylovers:['firstmeetings','manylovers']};
const WAYS={coast:['harbour',['You follow the shore north from the harbour, past the last boathouse and the last gull with good manners. It takes half the day.','Njal is going up the coast, and he has room in the boat. He puts you ashore in a small bay and promises to come back. "If the fish let me," he says.']],
river:['lake',['From Reed Lake you follow the river down. The path is narrow and wet, and it has its own ideas about where you are going.']],
market:['lake',['There is a market on the far side of Reed Lake today. You can hear it before you see it, and you can smell it before that.']],
road:['forest',['The path through the forest comes out on the big road. You walk for a good while without meeting anybody. Then that is over.']],
farm:['pasture',['On the other side of the hill is a farm where they need an extra pair of hands. Bergny has told them that you have two.','A boy has come over the hill with a message from a farm you hardly know. Could you come? He doesn\'t know why. He has forgotten it on the way.']],
hall:['hall',['There are other halls than the one in Alder Bay. This one is a day\'s walk down the coast, and the evening has already begun when you come in.']],
mound:['mound',['You have been past the green mound many times. Today you go a little further, to the next one. Nobody at home talks about that one.']],
forest:['forest',['You go further into the forest than you usually do. The birches stop, the spruces begin, and the path gets quiet.']],
village:['well',['You have an errand in a village further along the fjord. It is like Alder Bay, only with other people being angry with each other.']],
mountain:['pasture',['Behind the hill with the sheep the real mountain begins. You walk up until the sheep look like small white stones, and the stones look like sheep.']]};
const HOMES=['It is late when you can see the smoke over Alder Bay again. Somebody has kept some soup warm for you. Nobody asks anything until the bowl is empty.','You walk home the same way. It feels shorter, as it always does when you have something to think about.','When you get home, the goat is standing on the roof. She looks at you as if you were the one who had been gone too long.','On the way home you tell yourself the whole story once, so that you will have it ready when somebody asks. You leave out the part with the puddle.'];
const ways={};function wayTo(s){if(ways[s.id])return ways[s.id];const[at,L]=WAYS[s.where[0]]||WAYS.village,h=hash_(s.id);return ways[s.id]={scene:s.id,at,part:!(s.time||[]).length||s.time.includes('any')||s.time.length>1?'any':/night|evening/.test(s.time[0])?'evening':'day',who:'',label:s.title,way_in:L[h%L.length],way_home:HOMES[h%4],after:{},fix:[],love:/^(love|firstmeetings|manylovers)$/.test(packOf(s).pack),way:1}}
/* a small story: written for Alder Bay by parts 8 and 9, or with a simple way there while the pack is played */
const taleOf=id=>LT.tales.find(x=>x.scene===id)||(W&&TPK.test(W.jpk||'')&&tlScene(id)?wayTo(tlScene(id)):undefined);
const pkAll=()=>(PKS[W.jpk]||[W.jpk]).flatMap(k=>P.find(p=>p.pack===k).scenes),pkOwn=()=>P.find(p=>p.pack===W.jpk).scenes;
/* three stories of the pack stand open at a time, and a new one comes as soon as one has been told */
function pkFill(){const T=ta();T.o=T.o.filter(id=>{const x=taleOf(id);return x&&tlCan(x)});for(const s of[...pkOwn(),...pkAll()])if(T.o.length<3&&!T.o.includes(s.id)&&tlCan(taleOf(s.id)))T.o.push(s.id)}
/* how long it is until something waits again, when the season is the only thing in the way */
function pkWait(){const k=W.season;let n=0;for(let d=1;d<=YEAR&&!n;d++){W.season=seasonOf(W.day+d);if(W.season!==k&&pkAll().some(s=>tlCan(taleOf(s.id))))n=d}W.season=k;return n}
/* the two long stories about Toste */
function pkNext(){const L=pkOwn();if(W.jpk==='tostehunt'){const k=S;S={id:''};try{return huntFrom(L)}finally{S=k}}return L.find(s=>s.needs.flags==null||s.needs.flags.every(f=>flags.has(f))&&!(s.needs.not_flags||[]).some(f=>flags.has(f)))}
const partWhy=p=>p==='any'||(p==='evening')===(W.part===2)?'':p==='evening'?'Only in the evening. Wait for it at your camp':'Only in the daytime. Take a long rest first';
function pkOpen(){if(!W||!W.jpk||!flags.has('ho_start_done'))return[];if(OWN_T()){const s=pkNext();if(!s)return[];const ev=(s.time||[])[0]==='night';return[{s,at:W.jpk==='tostehunt'?'trail':ev?'hall':'well',why:partWhy(ev?'evening':'day'),w:'toste',k:'talk',l:s.title,t:s.title}]}
 pkFill();return ta().o.map(taleOf).filter(Boolean).map(x=>({x,at:x.at,why:partWhy(x.part),t:x.label}))}
const ownDoors=at=>OWN_T()?pkOpen().filter(x=>x.at===at):[];
/* the first button of the menu: on with the story, or the way to it */
let pkGo=null;function pkButton(at){pkGo=null;if(!W.jpk||!flags.has('ho_start_done'))return'';const L=pkOpen(),x=L.find(x=>x.at===at&&!x.why)||L.find(x=>!x.why)||L.find(x=>x.at===at)||L[0];
 if(!x){const n=OWN_T()?0:pkWait();if(!n)return'';pkGo=()=>scene(pass(n));return btn('data-pk="1"',ICO('forward'),'Let time pass until '+seasonOf(W.day+n),'The next story belongs there. It is '+dur(n)+' away',whyNot(n))}
 if(x.at!==at){pkGo=()=>place(x.at);return btn('data-pk="1"',ICO('compass'),'To the story: '+placeOf(x.at)[1],x.t+(x.why?W.part===2?'. In the daytime':'. In the evening':''))}
 if(x.why&&W.part===2){pkGo=()=>{W.from=at;rest('long')};return btn('data-pk="1"',ICO('home'),'Sleep until morning',x.t+' waits for daylight')}
 if(x.why){pkGo=()=>{W.part=2;W.late=0;tip='The sun goes down, and the evening comes.';place(at)};return btn('data-pk="1"',ICO('forward'),'Wait until the evening',x.t+' waits until then')}
 pkGo=()=>scene(x.s||tale(x.x));return btn('data-pk="1"',ICO('saga'),'Go on with the story',x.t)}
const pkGoal=()=>{const L=pkOpen(),x=L.find(x=>!x.why)||L[0];if(x)return'The story goes on: '+x.t+'. '+placeOf(x.at)[1]+(x.why?W.part===2?', in the daytime.':', in the evening.':'.');
 if(!OWN_T()&&pkWait())return'The next story waits for another season. Live your days as you like, or let time pass.';
 return W.jpk==='tostehunt'?'The hunt is over. You live in Alder Bay, and the days are your own now.':W.jpk==='tostegrave'?'Nine days, he said. The next part is not written yet. Until then the days are your own.':pkOwn().every(s=>flags.has(s.id+'_done'))?'These stories have been told. Your own goes on.':''};
/* who you came to love in a small story is your sweetheart in Alder Bay too, when they live nearby */
const STL={ask:'netmaker',birk:'birk',eld:'eld',vig:'vig',mild:'mild',ravn:'ravn'};
function taleLove(){for(const k in STL){const r=tlReal(STL[k]);if(!r||!HP.town.talks[r]||!grown(person(r)))continue;if(flags.has(k+'_ended')||flags.has(k+'_declined')&&!flags.has(k+'_lovers')){flags.delete('ho_lover_'+r);continue}if(flags.has(k+'_lovers')&&!flags.has('tl_'+k)){flags.add('tl_'+k);flags.add('ho_lover_'+r);W.bond[r]=Math.max(W.bond[r]||0,40)}}
 const a=tlReal('netmaker');if(a&&flags.has('ask_married')&&!W.spouse&&!taken()){flags.add('ho_with_'+a);flags.add('ho_engaged');flags.add('ho_married');world({marry:1},[])}}
/* ---- the trail, while the hunt is on ---- */
const TRAIL=['trail','On the trail','p6_1','The high road, the wet paths and the next hill. He has been here. He usually has.'];
HP.town.daily.trail=[['You find a boot print. You follow it with great care for a long time. It is your own.',{xp:3}],['An old man by the road has met Toste. He was tall. His wife has met him too. He was short. They were there at the same time.',{xp:3}],['Somebody has left half a loaf and a little salt on a flat stone. Under the bread lies a wood shaving, curled like a wave.',{food:1}],['You sing your grandmother\'s rhyme to keep your feet going. A crow listens to all of it, and then it flies off without a word.',{xp:3}],['You help a woman get her cart out of the mud. She pays you with a coin, and with a long story about the mud.',{silver:1}]];
HP.town.daily2.trail={aft:[['You sit down on a wall and eat your food. A goat comes and sits beside you. She seems to have been sitting here every day.',{xp:3}]],eve:[['You can hear a fiddle far off. You walk towards it. Then you can hear it behind you.',{xp:4}],['A family by the road lets you share their fire. You sing the rhyme for them. The smallest one wants to know if he ever gets his nose mended.',{food:1}]],night:[['The stars are so clear that you can see the whole road by them. Nobody is on it. Somebody was, not long ago.',{xp:4}],['You wake up because it is so quiet. Beside your fire lies a dry branch that you did not put there.',{xp:3}]]};
const trailOn=()=>!!W&&W.jpk==='tostehunt'&&!!pkNext(),townPlaces=()=>HP.town.places.filter(p=>p[0]!=='trail'||trailOn());
HP.town.places.push(TRAIL);
/* ---- the first page, and the beginning ---- */
function pkStart(){const k=W.jpk=JP;flags.add('ho_start_done');W.bond.bergny=25;W.ht={};for(const x of['th_','en_th_','tb_','tl_'])wipe(x);TLF.forEach(f=>flags.delete(f));
 if(OWN_T()){const s=k==='tostegrave'?pkOwn().find(s=>s.id==='tb_empty_grave'):pkOwn().find(s=>s.id==='th_ladle');W.part=2;W.here=k==='tostegrave'?'hall':'trail';if(k==='tostegrave'&&heroAge()<18)return town();return scene(s)}
 const s=pkOwn().find(s=>{W.season=(s.season||[]).find(y=>y!=='any')||'spring';return tlCan(taleOf(s.id))});if(!s){W.season='spring';return town()}
 const se=(s.season||[]).find(y=>y!=='any')||'spring';while(seasonOf(W.day)!==se)W.day++;W.season=se;const x=taleOf(s.id);W.ta={o:[s.id],d:W.day,say:[]};W.part=x.part==='evening'?2:0;W.here=x.at;pkFill();scene(tale(x))}
const pkSave=f=>/^(th|en_th|tb|tl)_/.test(f),slotSet=k=>{ADM=k==='wt.admired'?1:0;JP=/^wt\.(world|admired)$/.test(k)?'':k.slice(3)};
