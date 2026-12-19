/* Wyrdsaga app: makes the game talk to OpenRouter instead of Claude.
   Loaded BEFORE the game script. The key and model are stored only on this phone (localStorage).
   Same interface the game already uses: sample(prompt,{onText,signal,modelTier}) -> {text,truncated}, and sample.json(prompt) -> parsed JSON. */
(function(){
  const K='wyrd_or_key',M='wyrd_or_model',MQ='wyrd_or_model_quick';
  const DEF='nvidia/nemotron-3-ultra-550b-a55b:free';
  const MODELS=[['nvidia/nemotron-3-ultra-550b-a55b:free','Nemotron 3 Ultra (free)'],['z-ai/glm-5.3:free','GLM 5.3 (free)'],['google/gemma-4-31b-it:free','Gemma 4 31B (free)'],['nvidia/nemotron-3.5-super-vl:free','Nemotron 3.5 Super (free)']];
  const get=k=>{try{return localStorage.getItem(k)||''}catch(e){return''}};
  const cfg=()=>({key:get(K),model:get(M)||DEF,quick:get(MQ)||get(M)||DEF,think:get('wyrd_or_think')==='1'});
  const err=(code,msg)=>{const e=new Error(msg);e.code=code;return e};
  async function call(prompt,o={}){
    const c=cfg();if(!c.key)throw err('app_nokey','No OpenRouter key');
    const body={model:o.modelTier==='quick'?c.quick:c.model,stream:!!o.onText,messages:[{role:'user',content:prompt}]};
    if(!c.think)body.reasoning={enabled:false,exclude:true};
    const go=b=>fetch('https://openrouter.ai/api/v1/chat/completions',{method:'POST',signal:o.signal,
      headers:{'Authorization':'Bearer '+c.key,'Content-Type':'application/json','X-Title':'Wyrdsaga'},body:JSON.stringify(b)});
    let r;
    try{r=await go(body);if(r.status===400&&body.reasoning){delete body.reasoning;r=await go(body)}}
    catch(e){if(e.name==='AbortError')throw err('cancelled','cancelled');throw err('app_net','network')}
    if(!r.ok){const t=(await r.text()).slice(0,300);window.wyrdApp.last=r.status+' '+t;throw err(r.status===429?'rate_limited':r.status===401?'app_badkey':r.status===402?'app_credits':'app_http',t)}
    if(!o.onText){const j=await r.json();return{text:j.choices?.[0]?.message?.content||'',truncated:j.choices?.[0]?.finish_reason==='length'}}
    const rd=r.body.getReader(),dec=new TextDecoder();let buf='',text='',fin=null,sent=0,tm=0;
    const flush=()=>{tm=0;if(text.length>sent){const d=text.slice(sent);sent=text.length;o.onText({text,delta:d})}};
    try{for(;;){const{done,value}=await rd.read();if(done)break;buf+=dec.decode(value,{stream:true});
      let i;while((i=buf.indexOf('\n'))>=0){const line=buf.slice(0,i).trim();buf=buf.slice(i+1);
        if(!line.startsWith('data:'))continue;const d=line.slice(5).trim();if(d==='[DONE]')continue;
        let j;try{j=JSON.parse(d)}catch(e){continue}
        if(j.error){window.wyrdApp.last=String(j.error.message||'error');throw err('app_http',window.wyrdApp.last)}
        const ch=j.choices?.[0];const delta=ch?.delta?.content||'';if(ch?.finish_reason)fin=ch.finish_reason;
        if(delta){text+=delta;if(!tm)tm=setTimeout(flush,120)}}}}
    catch(e){if(tm)clearTimeout(tm);if(e.name==='AbortError')throw err('cancelled','cancelled');throw e.code?e:err('app_net','network')}
    if(tm)clearTimeout(tm);flush();
    if(!text.trim())throw err('app_empty','empty answer');
    return{text,truncated:fin==='length'};
  }
  const sample=Object.assign(call,{json:async(p,o)=>{const{text}=await call(p+'\n\nAnswer with JSON only, no other text.',o);const a=text.search(/[\[{]/),b=Math.max(text.lastIndexOf('}'),text.lastIndexOf(']'));return JSON.parse(text.slice(a,b+1))}});
  window.claude={use:async n=>n==='sample'?sample:null};
  window.wyrdApp={cfg,MODELS,DEF,last:'',setKey:k=>localStorage.setItem(K,k.trim()),setModel:m=>localStorage.setItem(M,m.trim()),setQuick:m=>localStorage.setItem(MQ,m.trim())};
  /* App settings panel in the menu */
  addEventListener('DOMContentLoaded',()=>{
    const $=s=>document.querySelector(s);if(!$('#appBox'))return;const c=cfg();
    $('#apKey').value=c.key;$('#apList').innerHTML=MODELS.map(([v,n])=>`<option value="${v}">${n}</option>`).join('');
    $('#apModel').value=get(M)||DEF;$('#apQuick').value=get(MQ);if($('#apThink'))$('#apThink').checked=c.think;
    const msg=t=>$('#apMsg').textContent=t;
    const store=()=>{window.wyrdApp.setKey($('#apKey').value);window.wyrdApp.setModel($('#apModel').value||DEF);const q=$('#apQuick').value.trim();q?window.wyrdApp.setQuick(q):localStorage.removeItem(MQ);if($('#apThink'))localStorage.setItem('wyrd_or_think',$('#apThink').checked?'1':'0')};
    $('#apSave').onclick=()=>{store();msg('Saved on this phone.')};
    $('#apTest').onclick=async()=>{store();msg('Asking the model …');try{const{text}=await call('Greet a traveller in one short sentence, like a Norse skald.');msg('✓ '+text.trim().slice(0,160))}catch(e){msg('✗ '+(e.code==='app_nokey'?'Paste your key first.':e.code==='app_badkey'?'The key was not accepted.':e.code==='rate_limited'?'Too many requests right now (free models have limits). Try again later.':'No answer: '+String(window.wyrdApp.last||e.message).slice(0,160)))}};
    if(!c.key){const n=$('#noAI');if(n)n.textContent='First tap ⚙ App settings below and paste your OpenRouter key.'}
  });
  if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));
})();
