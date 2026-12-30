/* How the hunt for the man no curse can touch ends (idea J, part 8). It stands on its own, without a town, so it keeps its own count: HT[scene]={n,s,hi,lo}. A scene that is played again counts once.
   Bad needs at least three bad things that were never put right. What comes of them waits on the road, most of it on the way home. Data: hunt_ends_src.py */
let HT={};const isHunt=s=>/^(en_)?th_/.test(s.id),huntEnd=s=>/^en_th_/.test(s.id);
function weighHunt(c,C){if(!/^th_/.test(S.id))return;const M=(C||[]).filter(x=>x.mark!=null).map(x=>x.mark),hi=Math.max(...M),lo=Math.min(...M);if(!isFinite(hi)||hi===lo)return;const t=HT[S.id]||(HT[S.id]={n:0,s:0,hi:0,lo:0});t.n++;t.s+=c.mark;t.hi+=hi;t.lo+=lo}
const huntBad=()=>[...flags].filter(f=>f.startsWith('ho_bad_th_')).length;
function hstand(){const t=Object.values(HT).reduce((a,x)=>({s:a.s+x.s,hi:a.hi+x.hi,lo:a.lo+x.lo}),{s:0,hi:0,lo:0}),r=t.hi>t.lo?(t.s-t.lo)/(t.hi-t.lo):.5,b=huntBad();return b>2&&r<=.4?'bad':b<2&&r>=.55?'good':'okay'}
function huntWipe(){HT={};for(const x of['th_','en_th','ho_bad_th_','ho_good_th_'])wipe(x)}
/* first what somebody is waiting to say, then the hunt itself, and when it is over the ending that was earned */
function huntNext(){const L=packOf(S).scenes,can=s=>s.id!==S.id&&mine(s.needs)&&s.needs.flags.every(f=>flags.has(f))&&!s.needs.not_flags.some(f=>flags.has(f));if(flags.has('en_th_bad_done'))return L.find(s=>s.id==='en_th_ice'&&can(s));if(flags.has('en_th_done'))return;return L.find(s=>/^th_d_/.test(s.id)&&can(s))||(flags.has('th_end')?L.find(s=>s.id==='en_th_'+hstand()&&can(s)):L.find(s=>!huntEnd(s)&&can(s)))}
/* what stands under the last text */
const huntSays=n=>S.id==='en_th_good'?'This is the good ending of the hunt for the man no curse can touch.':S.id==='en_th_okay'?'The hunt ends here, with a hole in the middle. It is one of three endings.':S.id==='en_th_bad'?'This is the sad ending of the hunt. But he has left you a message, and the days are getting colder.':S.id==='en_th_ice'?'The hunt ends here, and something else begins.':!n?'The end of this story.':flags.has('th_end')?'The hunt is over. The road home goes past people you have met.':'The end of this scene.';
