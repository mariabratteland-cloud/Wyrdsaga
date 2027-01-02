/* How the hero treats people adds up through the whole story (Mawk 29.12): every choice with a mark (-2 to 2) is counted, never the dice. The player never sees the number, only what comes of it.
   th = people, word or home. Data: deeds_src.py. W.deeds = {n: choices with a mark, s: sum, people, word, home} */
const deeds=()=>W.deeds||(W.deeds={n:0,s:0,people:0,word:0,home:0});
function weigh(c,C){if(!W||S.tale||W.jpk&&isHunt(S))weighHunt(c,C);if(!W)return;if(!W||c.mark==null)return;weighToste(c,C);const d=deeds();d.n++;d.s+=c.mark;if(c.th)d[c.th]+=c.mark}
/* a tempting choice must not always stand last: it gets a fixed place among the others */
function mixBad(s){const steps={};for(const k in s.steps){const st=s.steps[k],C=st.choices||[],B=C.filter(c=>c.bad);if(!B.length){steps[k]=st;continue}const L=C.filter(c=>!c.bad);for(const c of B){const h=[...s.id+c.t].reduce((a,x)=>(a*31+x.charCodeAt(0))%9973,7);L.splice(h%L.length,0,c)}steps[k]={...st,choices:L}}return{...s,steps}}
/* Mimir's well also shows what people will think of it */
const deedHint=c=>!c.mark?'':c.mark>0?'people will remember it well':'it will cost you later';
