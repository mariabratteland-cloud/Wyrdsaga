/* Hair colour (Mawk 28.12). The drawings are recoloured with masks: img/mood/hair_<folk>.webp holds the hair of the four heroes of a folk, hair_kids.webp that of the children. Made by design/mood_src/hair/ */
const HLOOK=@@HAIRDATA@@;
const HAIRS={g:['Golden blond','golden',[[70,52,30],[190,150,90],[245,220,160]]],a:['Ash blond','ash blond',[[60,55,45],[160,150,125],[225,218,195]]],s:['Strawberry blond','strawberry blond',[[75,40,22],[200,130,85],[245,200,150]]],r:['Red','red',[[60,18,8],[170,60,25],[235,130,70]]],u:['Auburn','auburn',[[45,15,10],[125,45,25],[195,100,60]]],l:['Light brown','light brown',[[45,30,18],[130,90,55],[200,160,115]]],d:['Dark brown','dark brown',[[28,18,12],[95,60,38],[170,125,85]]],k:['Black','black',[[8,8,10],[35,32,34],[95,90,92]]],S:['Silver-grey','silver-grey',[[60,60,64],[165,165,170],[235,235,238]]],W:['White','white',[[110,108,105],[215,213,208],[250,250,248]]]};
/* the hair that each hero was drawn with: wa wb ma mb */
const DRAWNHAIR={hum:'grla',dwarf:'ugdd',lelf:'arag',delf:'ukau',jot:'uala',hul:'ragl',valk:'rrgg',wolf:'ukdg',chg:'dgdg',hid:'aauu',sea:'aaal',fos:'urda',trl:'aral',hk:'rugu',god:'gggg'},PQ=['wa','wb','ma','mb'];
const drawnHair=(f,p)=>(DRAWNHAIR[pre0(f)]||'llll')[PQ.indexOf(p)]||'l';
/* a picture that is not ready yet has the address <file>#<colour>#<feeling>; it shows the painted hair for a moment, and is changed as soon as the new one is done */
const dyed={},dyeing={},dyeQ=[];let dyeOn=0;
const pic_=src=>new Promise((y,n)=>{const i=new Image();i.onload=()=>y(i);i.onerror=n;i.src=src});
function dress(base,code,end){const key=base+'#'+code;if(dyed[key])return dyed[key]+(end||'');if(!dyeing[key]){dyeing[key]=1;dyeQ.push([base,code,key]);dyeNext()}return key+(end||'#calm')}
async function dyeNext(){if(dyeOn)return;dyeOn=1;while(dyeQ.length){const[base,code,key]=dyeQ.shift();try{dyed[key]=await dye(base,code);document.querySelectorAll('img').forEach(i=>{const s=i.getAttribute('src')||'';if(s.startsWith(key+'#')||s===key)i.src=dyed[key]+(/t$|k$/.test(code.slice(1))?'':s.slice(key.length))})}catch(e){/* opened as a file, or no picture: the painted hair stays */}await new Promise(r=>setTimeout(r,0))}dyeOn=0}
/* code = colour + how: '' the whole sheet, t = only the calm face (for the small cards), k = a child */
async function dye(base,code){const kid=code[1]==='k',one=code[1]==='t',[,id,p]=kid?[0,base.match(/(a\d_\d)\.webp/)[1]]:base.match(/hero_([a-z]+)_([a-z]+)\.webp/),D=HLOOK[kid?'kid_'+id:id+'_'+p],q=PQ.indexOf(p);
 const[im,mk]=await Promise.all([pic_(base),pic_(kid?'img/mood/hair_kids.webp':`img/mood/hair_${id}.webp`)]);const w=kid?im.naturalWidth:one?360:1440,h=kid?im.naturalHeight:one?480:960,c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d',{willReadFrequently:true});
 if(kid)x.drawImage(mk,KIDPICS.indexOf(id)*180,0,180,240,0,0,w,h);else x.drawImage(mk,q%2*720,(q>>1)*480,one?180:720,one?240:480,0,0,w,h);
 const M=x.getImageData(0,0,w,h).data;x.clearRect(0,0,w,h);x.drawImage(im,0,0);const O=x.getImageData(0,0,w,h),P=O.data,C=HAIRS[code[0]][2],[lo,mid,hi]=D,at_=[0,lo*.55,lo,mid,hi,256],to=[[8,7,11],[14,12,18],...C,C[2]],T=new Uint8ClampedArray(768);
 for(let v=0,s=0;v<256;v++){while(v>=at_[s+1])s++;const u=(v-at_[s])/(at_[s+1]-at_[s]);for(let k=0;k<3;k++)T[v*3+k]=to[s][k]+(to[s+1][k]-to[s][k])*u}
 for(let i=0;i<P.length;i+=4){const m=M[i];if(m<4||!P[i+3])continue;const v=(P[i]*77+P[i+1]*150+P[i+2]*29>>8)*3,a=m/255;P[i]+=(T[v]-P[i])*a;P[i+1]+=(T[v+1]-P[i+1])*a;P[i+2]+=(T[v+2]-P[i+2])*a}
 x.putImageData(O,0,0);const u=c.toDataURL('image/webp',.86);return u.startsWith('data:image/webp')?u:c.toDataURL()}
const KIDPICS=['a8_1','a8_2','a8_3','a8_4','a1_4','a4_3','a9_2','a5_3'],kidImg=k=>{const p=kidPic(k);return p?dress(`img/npc/${p}.webp`,seenHair(k)+'k'):''};

/* ---- inheritance, as in real life (Mawk 28.12) ----
   Everybody has two of each gene, and gives one of them, by chance, to each child.
   r: the gene for red hair (MC1R). Red is hidden unless a child gets it from BOTH parents, so two dark parents can have a red child, and two red ones only have red ones.
   d: three genes that make hair darker, a little each (as OCA2, SLC45A2 and KITLG do). None of them = golden, all six = black. Two dark parents can have a fair child, but two golden ones cannot have a dark one.
   Grey and white come with age, or with magic, and are never inherited: then the colour from before counts. Many children start fair and get darker */
const REDS='sru',DARK={g:[0],a:[1],l:[2,3],d:[4,5],k:[6],s:[0,1],r:[2,3],u:[4,5]},SHADE={g:0,a:1,s:1,l:2.5,r:2.5,u:4.5,d:4.5,k:6},KINDS=['ga','sru','ld','k'],kindOf=c=>KINDS.findIndex(x=>x.includes(c));
/* the colour each person was born with, also for those who have gone grey */
const BORN={yusuf:'k',alva:'g',grelod:'u',njal:'l',hroar:'k',ubbe:'d',thorolf:'a',bergny:'d',drifa:'s',ylva:'r',rurik:'a',oddveig:'l',torgrim:'l',leif:'l',toste:'a',vigdis:'d',aslak:'u',skorri:'d',jorunn:'u',hallgerd:'l',finn:'g',ormhild:'u',eyvind:'l',sigrun:'d',torfi:'a',una:'d',kolbein:'d',aud:'a',hjalmar:'l',gunnvor:'r',ulfar:'d',sindri:'g',thyra:'d',bodvar:'d',eldrid:'k',hrolf:'l',svala:'u',arnkel:'l',dis:'a',halla:'r',vestein:'g',alfdis:'a',yngvi:'g',groa:'d',ragnvald:'g',tuva:'a',eilif:'u',geir:'k',liv:'r',torkel:'l',rannulf:'u',brenna:'u',isolf:'l',myrk:'a',frida:'r',ask:'l',omund:'d',leidolf:'a',gudny:'l',solva:'a',odin:'d',thor:'r',loki:'k',freyr:'g',njord:'l',heimdall:'g',bragi:'d',freyja:'s',skadi:'k',gefjon:'l',hulder:'d',huldrekall:'u',fossegrim:'s',nokk:'k',valkyrie:'l',light_elf:'g',dark_elf:'k',jotun_woman:'l',jotun_man:'r',troll_woman:'d',troll_man:'a',sea_woman:'s',selkie_man:'d',wolf_woman:'a',wolf_man:'k',bard:'u',embla:'r',steinvor:'l',hrolleif:'d',leik:'l',vala:'k',netmaker_w:'u',netmaker_m:'d',vigla:'d',ketil:'l',birk_w:'l',birk_m:'d',eld_w:'r',eld_m:'k',vig_w:'k',vig_m:'r',mild_w:'l',mild_m:'g',ravn_w:'l',ravn_m:'d'},GREY=['njal','thorolf','oddveig','torgrim','hallgerd','kolbein','groa','omund','hrolleif','vigla','ravn_w','ravn_m'];
const heroHair=()=>H.hair&&!'SW'.includes(H.hair)?H.hair:drawnHair(H.folk,H.f),anyOne=L=>L[Math.floor(Math.random()*L.length)];
function makeGenes(c,id){const n=anyOne(DARK[c]||DARK.l),d=[0,0,0,0,0,0];while(d.filter(Boolean).length<n)d[Math.floor(Math.random()*6)]=1;const r=REDS.includes(c)?[1,1]:Math.random()<(id==='yusuf'?.04:c==='k'?.15:.3)?[1,0]:[0,0];return{c,r,d}}
/* the genes of a person are the same for all their children */
function genesOf(id){const G=W.gen||(W.gen={}),c=id==='hero'?heroHair():BORN[id]||'l';if(!G[id]||id==='hero'&&G.hero.c!==c)G[id]=makeGenes(c,id);return G[id]}
const lookOf=g=>{const n=g.d.reduce((a,b)=>a+b,0);return g.r[0]&&g.r[1]?n<2?'s':n<4?'r':'u':n<1?'g':n<2?'a':n<4?'l':n<6?'d':'k'};
const childOf=(a,b)=>({r:[anyOne(a.r),anyOne(b.r)],d:[0,2,4].flatMap(i=>[a.d[i+Math.floor(Math.random()*2)],b.d[i+Math.floor(Math.random()*2)]])});
/* a, b: the parents. A foster child has the hair of somebody else's family */
function hairInit(k,a,b){if(k.hair)return;if(a&&b){k.g=childOf(genesOf(a),genesOf(b));k.hair=lookOf(k.g)}else k.hair=anyOne('gaallldrs');if('ld'.includes(k.hair)&&Math.random()<.5)k.fair=1}
const hasHair=k=>{if(!k.hair)hairInit(k,k.f||k.by&&'hero',k.m||k.by);return k},seenHair=k=>hasHair(k).fair&&kage(k)<8?k.hair==='d'?'l':'a':k.hair,hairWord=c=>HAIRS[c][1];
const oldHair=id=>id==='hero'?'SW'.includes(H.hair||'-'):GREY.includes(id);
/* who the hair comes from, in a few words for the list and as a small piece of story */
function hairFrom(k){if(!k.by)return'';const v=kindOf(seenHair(k)),me=v===kindOf(heroHair()),it=v===kindOf(BORN[k.by]||'l');return me&&it?'both':me?'you':it?'them':''}
function hairShort(k){const f=hairFrom(k),n=k.by?first(k.by):'';return cap(hairWord(seenHair(k)))+' hair'+(f==='both'?', like both of you':f==='you'?oldHair('hero')?', like yours used to be':', like yours':f==='them'?oldHair(k.by)?`, like ${n}'s used to be`:`, like ${n}'s`:'')}
function hairLine(k){if(!k.by)return'';const v=seenHair(k),n=first(k.by),f=hairFrom(k),t=`${k.name} has ${hairWord(v)} hair, as fine as a spider's web. `,h=heroHair(),p=BORN[k.by]||'l',S_=SHADE;
 if(k.fair)return t+'"It will not stay like that," says Bergny. "It gets darker when they learn to run.'+(SHADE[heroHair()]>2&&!REDS.includes(heroHair())?' It did with you, too."':' It is like that with half the children in this village."');
 if(f==='both')return t+'Nobody has to ask where it comes from. You both have it.';
 if(f==='you')return t+(oldHair('hero')?'That is how your own hair looked, before it changed.':`That is your hair. ${n} says it again and again, and sounds very pleased about it.`);
 if(f==='them')return t+(oldHair(k.by)?`That is how ${n}'s hair looked, before it went grey.`:`That is ${n}'s hair. Everybody who comes to visit says so, as if they were the first to see it.`);
 if(REDS.includes(v))return t+`Neither you nor ${n} has red hair. "Then it was hiding in both of you," says Bergny. "It can hide in a family for a hundred years, and then one day it looks out again."`;
 if(S_[v]<Math.min(S_[h],S_[p]))return t+`It is lighter than yours, and lighter than ${n}'s. "Then it was hiding in both of you," says Bergny. "Your grandmother was as fair as a field of barley."`;
 if(S_[v]>Math.max(S_[h],S_[p]))return t+`It is darker than yours, and darker than ${n}'s. "That is my father's hair," says Bergny at once, and she has to look out of the window for a while.`;
 return t+`It is something in between yours and ${n}'s, as if they had made a deal.`}
