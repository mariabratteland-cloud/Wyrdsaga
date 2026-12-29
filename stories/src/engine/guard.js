/* If something goes wrong in the middle of the story, the page must not just stop (Mawk 29.12: a crash while playing). The journey is saved all the time, so we offer to go on from there, and keep the last problem so that it can be sent to Claude */
let badAt=0,badN=0;
function trouble(msg,stack){if(!msg||/ResizeObserver|^Script error/.test(msg))return;const o={msg:String(msg).slice(0,300),stack:String(stack||'').slice(0,900),scene:S?S.id+' '+S.k:'',place:W?W.here||'':'',day:W?W.day:0,at:Date.now()};try{localStorage.setItem('wt.problem',JSON.stringify(o))}catch(e){}
 badN=Date.now()-badAt<60000?badN+1:1;badAt=Date.now();let e=$('#oops');if(!e){e=document.createElement('div');e.id='oops';e.setAttribute('role','alert');document.body.append(e)}
 e.innerHTML=`<b>Something went wrong here.</b><p>Your journey is saved, and nothing is lost.</p><div class="row"><button class="wood go" id="og">Go on from the last save</button><button class="wood" id="oc">Close</button></div>`;
 $('#oc').onclick=()=>e.remove();$('#og').onclick=()=>{e.remove();again_()}}
/* the last save first. If that one goes wrong too, the automatic ones, from the newest to the oldest, and then the front page */
function again_(){const k=slot(),L=[autoGet(k),...items().filter(x=>x.slot===k).map(x=>x.o)].filter(Boolean);if(tabNow)panel('');for(const o of L.slice(badN>1?1:0)){try{play(JSON.parse(JSON.stringify(o)));return}catch(e){}}home()}
addEventListener('error',e=>{if(e.message)trouble(e.message,e.error&&e.error.stack)});
/* a picture that did not arrive (a weak net, or a busy phone) is asked for again, three times at most (Mawk 29.12: the Cheats icon was broken) */
addEventListener('error',e=>{const i=e.target;if(!i||i.tagName!=='IMG'||!i.getAttribute('src'))return;const u=i.getAttribute('src'),n=+(i.dataset.again||0);if(n>2||/^data:/.test(u))return;i.dataset.again=n+1;
 setTimeout(()=>{if(i.isConnected&&i.getAttribute('src')===u){const [f,h]=u.split('#');i.src=f.replace(/[?&]again=\d/,'')+'?again='+(n+1)+(h?'#'+h:'')}},700*(n+1))},true);
/* a promise that fails is nearly always a picture or a save that had to wait: it is only written down */
addEventListener('unhandledrejection',e=>{try{localStorage.setItem('wt.problem',JSON.stringify({msg:'later: '+String(e.reason&&e.reason.message||e.reason).slice(0,300),stack:String(e.reason&&e.reason.stack||'').slice(0,900),at:Date.now()}))}catch(x){}});
const problemTxt=()=>{try{const o=JSON.parse(localStorage.getItem('wt.problem')||'null');return o?`<details><summary>The last problem</summary><p class="hint">Send this to Claude, and it can be fixed.</p><textarea readonly aria-label="The last problem" rows="5">${esc(new Date(o.at).toISOString().slice(0,16)+' '+[o.msg,o.scene,o.place,o.day&&'day '+o.day,o.stack].filter(Boolean).join(' | '))}</textarea></details>`:''}catch(e){return''}};
