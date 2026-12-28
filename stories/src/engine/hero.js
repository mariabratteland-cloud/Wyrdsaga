/* the hero on the stage, with a face that follows the text. Works for every hero with drawings in img/mood/hero_<folk>_<wa|wb|ma|mb>.webp: one sheet with all eight faces (an artifact holds at most 512 files), #feeling picks the face in template.html's CSS */
const pre0=f=>(FOLK.find(x=>x[0]===f)||FOLK[0])[1],drawn=(f,p)=>MOODS['hero_'+pre0(f)+'_'+p]||null;
const portrait=(f,p,g,h,one)=>{const L=drawn(f,p);return L&&L.length===8?h&&HAIRS[h]&&HLOOK[pre0(f)+'_'+p]?dress(`img/mood/hero_${pre0(f)}_${p}.webp`,h+(one?'t':''),one?'':'#'+(L.includes(g)?g:'calm')):`img/mood/hero_${pre0(f)}_${p}.webp#${L.includes(g)?g:'calm'}`:`img/av/${pre0(f)}_${p}.webp`};
const face=g=>portrait(H.folk,H.f,g||'calm',H.hair),alive=()=>(drawn(H.folk,H.f)||[]).length===8;
/* what the hero feels: only from sentences about "you", outside the quotes */
const YOU=[['happy',/\byou (?:\w+ ){0,3}(?:laugh|laughing|smile|cheer|dance|grin|sing)\b|\byou (?:have never|are|feel|were)(?: \w+){0,2} (?:happy|glad|proud|pleased|rested|married)\b|\bboth of you (?:laugh|smile)|\byou .{0,40}and he laughs too\b/i],
['afraid',/\byou (?:are|feel|get|were)(?: \w+)? (?:afraid|frightened|scared|nervous|cold all)\b|\byou (?:\w+ )?(?:scream|hide|run for|freeze|hold your breath|cannot see the land)\b|\byour (?:heart (?:beats|hammers|pounds)|knees (?:shake|tremble|knock)|legs shake|hands (?:are )?shak)|\bteeth in your\b|past your face\b/i],
['sad',/\byou (?:\w+ )?(?:cry|weep|sob|swallow|miss (?:him|her|them|it))\b|\byou (?:are|feel)(?: \w+)? (?:sad|sorry|lonely|ashamed)\b|\btears run down your|\byour (?:eyes sting|throat)/i],
['shy',/\byou (?:\w+ )?(?:blush|stammer|turn red|go red|look away)\b|\byour (?:face|cheeks|ears) (?:is|are|go|turn|get|grow)\b|\b(?:he|she|\w+) (?:\w+ )?kisses you\b|\btakes your (?:hand|hands|face)\b|\bkisses your\b/i],
['flirty',/\byou (?:\w+ )?(?:kiss|wink|tease|lean closer|flirt|pull (?:him|her) (?:close|down|to you))\b/i],
['surprised',/\byou (?:\w+ )?(?:stare|gasp|jump back|blink|fall|slip|stumble|lose your (?:balance|footing)|cannot (?:answer|believe|say anything))\b|\byou have never (?:seen (?:one|anything|any)|heard (?:anything|a|him use))\b/i],
['angry',/\byou (?:\w+ )?(?:slam|glare|snap at)\b|\byou (?:are|get|feel)(?: \w+)? (?:angry|furious|cross)\b/i]];
/* what the hero chose to do */
const CHOSE=[['flirty',/^(?:kiss|flirt|wink|tease|dance with|take (?:his|her) hand|hold (?:his|her) hand|move closer|sit closer)|\bkiss (?:him|her|them)\b/i],['shy',/\b(?:love (?:him|her)|marry|ask (?:him|her) to (?:stay|dance)|that you like)\b/i],['angry',/^(?:threaten|fight|argue|attack|push|refuse|challenge)\b/i],['sad',/\b(?:sorry|goodbye|apologi[sz]e|comfort)\b/i],['afraid',/^(?:hide|run|flee|creep|sneak)\b/i],['happy',/^(?:laugh|joke|sing|play|dance|join|cheer|thank)\b/i]];
const DREAD=/\b(?:wolf's teeth|swords?|torches|draug|claws|drown\w*|blood runs|dead man|corpse|growls)\b/i;
const firstFeel=(L,t)=>{let g='',at=1e9;for(const [k,re] of L){const h=re.exec(t);if(h&&h.index<at&&!/\b(?:not|never|nobody|if|before|without)\b[^.,]*$/i.test(t.slice(Math.max(0,h.index-20),h.index))){at=h.index;g=k}}return g};
function heroMood(c){if(c.die)return c.seen?c.die.w?'happy':'surprised':'calm';if(c.fx==='swirl')return'happy';const t=(c.t||'').replace(/"[^"]*"/g,' '),a=firstFeel(YOU,t)||(c.my?firstFeel(CHOSE,c.my.replace(/^[“"]/,'')):'');if(a)return a;
 const w=c.w;if(w&&w.main){const g=((moodOf(w.main,c.t||'',{main:w.main,mood:c.mood})||'').match(/[_#]([a-z]+)(?:\.webp)?$/)||[])[1]||feel(own(w.main,c.t||''));if(g==='flirty'&&/\bkiss|\blove you|\bbeautiful|\byour (?:hand|face|eyes|cheek|hair)/i.test(c.t))return'shy';if(g==='sad')return'sad';if(g==='happy'&&/\blaugh/i.test(t))return'happy'}
 return DREAD.test(t)?'afraid':'calm'}
/* puts the hero to the left of the others. With three others there is only room for the small picture at the top */
function heroShow(c){const wh=$('#wh'),n=c.w?Math.min(3,c.w.L.length):0,want=alive()&&(n<3||c.fx==='swirl');let f=wh.querySelector('[data-hero]');if(!want){if(f)f.remove();return}
 if(!f){f=document.createElement('figure');f.dataset.hero=1;f.className='cut';f.innerHTML='<img alt=""><figcaption></figcaption>';f.lastChild.textContent=called()||'You';wh.prepend(f)}
 const g=heroMood(c),u=face(g),im=f.firstChild;if(im.getAttribute('src')!==u)im.src=u;f.classList.toggle('on',!n||g!=='calm'||!!c.die||c.fx==='swirl');const s=$('#hu .f');if(s&&s.getAttribute('src')!==u)s.src=u}
