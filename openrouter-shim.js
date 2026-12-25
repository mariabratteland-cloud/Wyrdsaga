/* Wyrdsaga app: makes the game talk to OpenRouter instead of Claude.
   Loaded BEFORE the game script. The key and model are stored only on this phone (localStorage).
   Same interface the game already uses: sample(prompt,{onText,signal,modelTier}) -> {text,truncated}, and sample.json(prompt) -> parsed JSON. */
(function(){
  const K='wyrd_or_key',M='wyrd_or_model',MQ='wyrd_or_model_quick';
  const DEF='nvidia/nemotron-3-ultra-550b-a55b:free';
  const MODELS=[['nvidia/nemotron-3-ultra-550b-a55b:free','Nemotron 3 Ultra (free)'],['z-ai/glm-5.3:free','GLM 5.3 (free)'],['google/gemma-4-31b-it:free','Gemma 4 31B (free)'],['nvidia/nemotron-3.5-super-vl:free','Nemotron 3.5 Super (free)']];
  const get=k=>{try{return localStorage.getItem(k)||''}catch(e){return''}};
  /* only the key itself: a pasted message often brings spaces, line breaks or words along, and the browser then refuses to send anything */
  const cleanKey=k=>{const t=String(k||'').replace(/[\u2010-\u2015\u2212]/g,'-');const m=t.match(/sk-or-[A-Za-z0-9_-]+/i);return m?m[0].replace(/^sk-or-/i,'sk-or-'):t.replace(/[^\x21-\x7e]/g,'')};
  const cfg=()=>({key:cleanKey(get(K)),model:get(M)||DEF,quick:get(MQ)||get(M)||DEF,think:get('wyrd_or_think')==='1'});
  const err=(code,msg)=>{const e=new Error(msg);e.code=code;return e};
  const wait=(ms,sig)=>new Promise(res=>{if(sig&&sig.aborted)return res();const end=()=>{clearTimeout(t);if(sig)sig.removeEventListener('abort',end);res()},t=setTimeout(end,ms);if(sig)sig.addEventListener('abort',end)});
  /* until the game is on the screen again, or the player presses stop */
  const shown=sig=>new Promise(res=>{const f=()=>{if(document.visibilityState==='hidden'&&!(sig&&sig.aborted))return;document.removeEventListener('visibilitychange',f);if(sig)sig.removeEventListener('abort',f);res()};document.addEventListener('visibilitychange',f);if(sig)sig.addEventListener('abort',f);f()});
  /* Phones cut the line when the screen goes dark or another app is opened: keep the screen on while waiting, and ask again by itself (up to 3 tries). */
  async function call(prompt,o={}){
    let lock=null;try{lock=navigator.wakeLock?.request('screen');lock&&lock.catch(()=>{})}catch(e){}
    try{for(let n=1;;n++){const t0=Date.now();let away=document.visibilityState==='hidden';const hid=()=>{if(document.visibilityState==='hidden')away=true};document.addEventListener('visibilitychange',hid);
      try{return await once(prompt,o,n)}
      catch(e){if(e.code!=='app_net'||(o.signal&&o.signal.aborted))throw o.signal&&o.signal.aborted?err('cancelled','cancelled'):e;
        window.wyrdApp.last=e.message+' · try '+n+' · '+Math.round((Date.now()-t0)/1000)+' s'+(away?' · screen was off':'')+(navigator.onLine===false?' · phone is offline':'');
        if(n>=3)throw e;await shown(o.signal);await wait(n*1200,o.signal);if(o.signal&&o.signal.aborted)throw err('cancelled','cancelled')}
      finally{document.removeEventListener('visibilitychange',hid)}}}
    finally{if(lock)lock.then(l=>l.release()).catch(()=>{})}
  }
  async function once(prompt,o,n){
    const c=cfg();if(!c.key)throw err('app_nokey','No OpenRouter key');
    /* always streamed: an iPhone gives up when nothing arrives for a minute */
    const body={model:o.modelTier==='quick'?c.quick:c.model,stream:true,messages:[{role:'user',content:prompt}]};
    if(!c.think)body.reasoning={enabled:false,exclude:true};
    const head={'Authorization':'Bearer '+c.key,'Content-Type':'application/json'};if(n<2)head['X-Title']='Wyrdsaga';
    const go=b=>fetch('https://openrouter.ai/api/v1/chat/completions',{method:'POST',signal:o.signal,headers:head,body:JSON.stringify(b)});
    const net=(e,w)=>e.name==='AbortError'?err('cancelled','cancelled'):err('app_net',w+': '+String(e.message||e.name).slice(0,80));
    let r;
    try{r=await go(body);if(r.status===400&&body.reasoning){delete body.reasoning;r=await go(body)}}
    catch(e){throw net(e,'could not connect')}
    if(!r.ok){const t=(await r.text().catch(()=>'')).slice(0,300);window.wyrdApp.last=r.status+' '+t;throw err(r.status===429?'rate_limited':r.status===401?'app_badkey':r.status===402?'app_credits':'app_http',t)}
    const rd=r.body.getReader(),dec=new TextDecoder();let buf='',text='',fin=null,sent=0,tm=0;
    const flush=()=>{tm=0;if(o.onText&&text.length>sent){const d=text.slice(sent);sent=text.length;o.onText({text,delta:d})}};
    const eat=line=>{line=line.trim();if(!line.startsWith('data:'))return;const d=line.slice(5).trim();if(d==='[DONE]'){fin=fin||'stop';return}
      let j;try{j=JSON.parse(d)}catch(e){if(fin)return;throw new Error('a damaged piece in the answer')}
      if(j.error){window.wyrdApp.last=String(j.error.message||'error');throw err('app_http',window.wyrdApp.last)}
      const ch=j.choices?.[0];const delta=ch?.delta?.content||'';if(ch?.finish_reason)fin=ch.finish_reason;
      if(delta){text+=delta;if(!tm)tm=setTimeout(flush,120)}};
    /* silence for 75 seconds = the line is dead: cut it, and call() asks again */
    let stop;const stopped=new Promise((_,no)=>{stop=()=>{no(err('cancelled','cancelled'));rd.cancel().catch(()=>{})}});stopped.catch(()=>{});if(o.signal)o.signal.addEventListener('abort',stop,{once:true});
    const next=()=>{let t;return Promise.race([stopped,rd.read(),new Promise((_,no)=>{t=setTimeout(()=>{no(new Error('silent for 75 seconds'));rd.cancel().catch(()=>{})},window.wyrdApp.quiet)})]).finally(()=>clearTimeout(t))};
    try{for(;;){const{done,value}=await next();if(done)break;buf+=dec.decode(value,{stream:true});
      let i;while((i=buf.indexOf('\n'))>=0){const line=buf.slice(0,i);buf=buf.slice(i+1);eat(line)}}eat(buf);if(text&&!fin)throw new Error('ended too early');if(fin==='error')throw new Error('the model stopped with an error')}
    catch(e){if(tm)clearTimeout(tm);throw e.code&&typeof e.code==='string'?e:net(e,'the line was cut')}
    if(tm)clearTimeout(tm);flush();
    /* a filtered answer is only half a scene: nothing is changed */
    if(fin==='content_filter'){window.wyrdApp.last='content filter';throw err('app_filter','content filter')}
    if(!text.trim())throw err('app_empty','empty answer');
    return{text,truncated:fin==='length'};
  }
  const sample=Object.assign(call,{json:async(p,o)=>{const{text,truncated}=await call(p+'\n\nAnswer with JSON only, no other text.',o);if(truncated)throw err('cut','half a JSON answer');const a=text.search(/[\[{]/),b=Math.max(text.lastIndexOf('}'),text.lastIndexOf(']'));if(a<0||b<a)throw err('app_empty','no JSON in the answer');return JSON.parse(text.slice(a,b+1))}});
  window.claude={use:async n=>n==='sample'?sample:null};
  window.wyrdApp={quiet:75000,cfg,MODELS,DEF,last:'',setKey:k=>localStorage.setItem(K,cleanKey(k)),setModel:m=>localStorage.setItem(M,m.trim()),setQuick:m=>localStorage.setItem(MQ,m.trim())};
  /* App settings panel in the menu */
  addEventListener('DOMContentLoaded',()=>{
    const $=s=>document.querySelector(s);if(!$('#appBox'))return;const c=cfg();
    $('#apKey').value=c.key;$('#apList').innerHTML=MODELS.map(([v,n])=>`<option value="${v}">${n}</option>`).join('');
    $('#apModel').value=get(M)||DEF;$('#apQuick').value=get(MQ);if($('#apThink'))$('#apThink').checked=c.think;
    const msg=t=>$('#apMsg').textContent=t;
    const store=()=>{window.wyrdApp.last='';window.wyrdApp.setKey($('#apKey').value);$('#apKey').value=cfg().key;window.wyrdApp.setModel($('#apModel').value||DEF);const q=$('#apQuick').value.trim();q?window.wyrdApp.setQuick(q):localStorage.removeItem(MQ);if($('#apThink'))localStorage.setItem('wyrd_or_think',$('#apThink').checked?'1':'0')};
    $('#apSave').onclick=()=>{store();msg('Saved on this phone.')};
    $('#apTest').onclick=async()=>{store();msg('Asking the model …');try{const{text}=await call('Greet a traveller in one short sentence, like a Norse skald.');msg('✓ '+text.trim().slice(0,160))}catch(e){msg('✗ '+(e.code==='app_nokey'?'Paste your key first.':e.code==='app_badkey'?'The key was not accepted.':e.code==='rate_limited'?'Too many requests right now (free models have limits). Try again later.':'No answer: '+String(window.wyrdApp.last||e.message).slice(0,160)))}};
    if(!c.key){const n=$('#noAI');if(n)n.textContent='First tap ⚙ App settings below and paste your OpenRouter key.'}
  });
  if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));
})();
