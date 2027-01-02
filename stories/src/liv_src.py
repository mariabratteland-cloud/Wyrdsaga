"""The second, third, fourth and later child (Mawk 31.12): livN_raw.json from ChatGPT -> tester/liv.json, used by tester/looks.js.
{person: {key: {2..5: [{t text, s only when the youngest is one to four, k how many children aged 2 to 15 must be at home, r [[choice, answer]]}]}}}"""
import json,glob,re
FIX=[('"Is my kitchen going somewhere?"','"Is my house going somewhere?"'),('There is a little snort from the kitchen.','There is a little snort from inside the house.'),
('Your monthly bleeding is late, woke hungry and went straight to the chest','Your monthly bleeding is late. You woke up hungry this morning, and went straight to the chest'),
('a second hungry visitor in a nightshirt','a second hungry visitor in a very long shirt'),
('Say you are still working it out','Say you think so, but are not quite sure'),
('The minute that hand comes off','The moment that hand comes off'),('People down by the shore are bringing the chairs.','People down by the shore are bringing the benches.'),('a long row of chairs rises into the air','a long row of benches rises into the air'),('Suggest a family meeting','Suggest calling everybody together'),('some dried berries and the end of a candle.','some dried berries and a bit of string.'),("You point to the way she's lying.",'You point to the way those fingers are folded.')]
# needs children at home who are old enough to run about and talk
KIDS='''hero.sign.3.1 hero.sign.5.0 hero.sign.5.1 hero.sign.5.2 hero.sign.5.3 hero.sign.5.4 toste.tell.3.1 toste.tell.4.0 toste.tell.4.1 toste.tell.5.0 toste.tell.5.1 toste.tell.5.3 toste.guesses.5.0
toste.belly.4.0 toste.belly.5.0 toste.belly.5.1 toste.kick.2.1 toste.kick.3.0 toste.kick.3.1 toste.kick.4.0 toste.kick.4.1 toste.kick.5.0 toste.kick.5.1 toste.heavy.3.0 toste.heavy.3.1 toste.heavy.4.0 toste.heavy.5.0 toste.heavy.5.1
toste.birth.5.0 toste.after.2.0 toste.after.3.0 toste.after.3.1 toste.after.4.0 toste.after.4.1 toste.after.5.0 toste.after.5.1
rurik.tell.5.0 rurik.guesses.5.0 rurik.belly.5.0 rurik.kick.2.0 rurik.kick.3.0 rurik.kick.3.1 rurik.kick.4.0 rurik.kick.5.0 rurik.heavy.4.0 rurik.heavy.5.0 rurik.after.2.0 rurik.after.3.1 rurik.after.4.0 rurik.after.5.0
yusuf.tell.4.0 yusuf.tell.5.0 yusuf.guesses.5.0 yusuf.belly.4.0 yusuf.belly.5.0 yusuf.kick.2.0 yusuf.kick.3.0 yusuf.kick.3.1 yusuf.kick.4.0 yusuf.kick.5.0 yusuf.heavy.3.0 yusuf.heavy.4.0 yusuf.heavy.5.0 yusuf.after.2.0 yusuf.after.3.0 yusuf.after.3.1 yusuf.after.4.0 yusuf.after.5.0
aslak.tell.5.0 aslak.guesses.5.0 aslak.belly.3.0 aslak.belly.5.0 aslak.kick.2.0 aslak.kick.3.0 aslak.kick.3.1 aslak.kick.4.0 aslak.kick.5.0 aslak.heavy.5.0 aslak.birth.4.0 aslak.birth.5.0 aslak.after.2.0 aslak.after.3.0 aslak.after.3.1 aslak.after.4.0 aslak.after.5.0
ylva.she.5.0 ylva.belly.4.0 ylva.belly.5.0 ylva.kick.2.0 ylva.kick.3.0 ylva.kick.3.1 ylva.kick.4.0 ylva.kick.5.0 ylva.heavy.5.0 ylva.birth.5.0 ylva.after.2.0 ylva.after.3.1 ylva.after.5.0
vigdis.she.5.0 vigdis.belly.3.1 vigdis.belly.4.0 vigdis.belly.5.0 vigdis.kick.2.0 vigdis.kick.3.0 vigdis.kick.3.1 vigdis.kick.4.0 vigdis.kick.5.0 vigdis.heavy.4.0 vigdis.heavy.5.0 vigdis.after.2.0 vigdis.after.3.1 vigdis.after.4.0 vigdis.after.5.0
alva.she.5.0 alva.belly.3.1 alva.belly.5.0 alva.kick.2.0 alva.kick.3.0 alva.kick.3.1 alva.kick.4.0 alva.kick.5.0 alva.heavy.5.0 alva.after.2.0 alva.after.3.0 alva.after.3.1 alva.after.4.0 alva.after.5.0
men.warm.kick.2.0 men.warm.after.2.0 men.warm.belly.3.0 men.warm.kick.3.0 men.warm.belly.4.0 men.warm.kick.4.0 men.warm.tell.5.0 men.warm.belly.5.0 men.warm.kick.5.0 men.warm.birth.5.0 men.warm.after.5.0
men.gruff.kick.2.0 men.gruff.after.2.0 men.gruff.kick.3.0 men.gruff.after.3.0 men.gruff.belly.4.0 men.gruff.kick.4.0 men.gruff.after.4.0 men.gruff.tell.5.0 men.gruff.belly.5.0 men.gruff.kick.5.0 men.gruff.birth.5.0 men.gruff.after.5.0
men.shy.kick.2.0 men.shy.after.2.0 men.shy.kick.3.0 men.shy.after.3.0 men.shy.kick.4.0 men.shy.tell.5.0 men.shy.belly.5.0 men.shy.kick.5.0 men.shy.birth.5.0 men.shy.after.5.0
men.proud.kick.2.0 men.proud.kick.3.0 men.proud.kick.4.0 men.proud.after.4.0 men.proud.tell.5.0 men.proud.belly.5.0 men.proud.kick.5.0 men.proud.birth.5.0 men.proud.after.5.0
men.merry.kick.2.0 men.merry.after.2.0 men.merry.kick.3.0 men.merry.belly.4.0 men.merry.kick.4.0 men.merry.after.4.0 men.merry.tell.5.0 men.merry.belly.5.0 men.merry.kick.5.0 men.merry.birth.5.0 men.merry.after.5.0
men.odd.kick.2.0 men.odd.after.2.0 men.odd.kick.3.0 men.odd.after.3.0 men.odd.kick.4.0 men.odd.after.4.0 men.odd.tell.5.0 men.odd.belly.5.0 men.odd.kick.5.0 men.odd.birth.5.0 men.odd.after.5.0
women.warm.belly.2.0 women.warm.kick.2.0 women.warm.after.2.0 women.warm.kick.3.0 women.warm.after.3.0 women.warm.belly.4.0 women.warm.kick.4.0 women.warm.after.4.0 women.warm.she.5.0 women.warm.belly.5.0 women.warm.kick.5.0 women.warm.birth.5.0 women.warm.after.5.0
women.gruff.kick.2.0 women.gruff.after.2.0 women.gruff.kick.3.0 women.gruff.kick.4.0 women.gruff.she.5.0 women.gruff.belly.5.0 women.gruff.kick.5.0 women.gruff.birth.5.0 women.gruff.after.5.0
women.shy.kick.2.0 women.shy.after.2.0 women.shy.kick.3.0 women.shy.she.4.0 women.shy.belly.4.0 women.shy.kick.4.0 women.shy.after.4.0 women.shy.she.5.0 women.shy.belly.5.0 women.shy.kick.5.0 women.shy.birth.5.0 women.shy.after.5.0
women.proud.kick.2.0 women.proud.after.2.0 women.proud.kick.3.0 women.proud.after.3.0 women.proud.belly.4.0 women.proud.kick.4.0 women.proud.she.5.0 women.proud.belly.5.0 women.proud.kick.5.0 women.proud.birth.5.0 women.proud.after.5.0
women.merry.kick.2.0 women.merry.kick.3.0 women.merry.after.3.0 women.merry.belly.4.0 women.merry.kick.4.0 women.merry.after.4.0 women.merry.belly.5.0 women.merry.kick.5.0 women.merry.birth.5.0 women.merry.after.5.0
women.odd.kick.2.0 women.odd.kick.3.0 women.odd.after.3.0 women.odd.belly.4.0 women.odd.kick.4.0 women.odd.after.4.0 women.odd.she.5.0 women.odd.belly.5.0 women.odd.kick.5.0 women.odd.birth.5.0 women.odd.after.5.0
bergny.news.4.0 bergny.news.5.0 bergny.news.5.1 bergny.birth.3.0 bergny.birth.4.1 bergny.birth.5.0 bergny.birth.5.1 oddveig.news.3.0 oddveig.news.5.0 oddveig.news.5.1 oddveig.birth.5.0 oddveig.birth.5.1'''.split()
# everybody without words of their own: which nature they have (part 4)
NATURE={'men':{'warm':'thorolf eyvind kolbein bodvar vestein netmaker_m huldrekall jotun_man wolf_man','gruff':'hroar torgrim ulfar hrolf eilif isolf eld_m ravn_m troll_man',
'shy':'ubbe sindri yngvi rannulf birk_m mild_m nokk dark_elf','proud':'ragnvald omund leidolf hrolleif ketil','merry':'njal skorri finn torfi arnkel torkel bard leik selkie_man','odd':'hjalmar geir myrk ask vig_m fossegrim'},
'women':{'warm':'una dis groa vala netmaker_w jotun_woman wolf_woman','gruff':'oddveig hallgerd ormhild halla brenna steinvor vigla eld_w ravn_w troll_woman','shy':'jorunn birk_w mild_w',
'proud':'sigrun gunnvor eldrid solva valkyrie','merry':'grelod drifa thyra svala liv gudny hulder','odd':'aud alfdis tuva frida embla vig_w light_elf sea_woman'}}
# from the sixth child on, when their own words have been used, those of a nature close to theirs
NEAR={'warm':'merry','merry':'warm','gruff':'proud','proud':'gruff','shy':'warm','odd':'merry'}
MORE={'toste':['men.merry','men.warm'],'rurik':['men.shy','men.gruff'],'yusuf':['men.warm','men.merry'],'aslak':['men.merry','men.proud'],'ylva':['women.proud','women.gruff'],'vigdis':['women.gruff','women.proud'],'alva':['women.merry','women.warm']}

TOK={'o','age','o.he','o.him','o.his','o.He','o.Him','o.His','n','child','nth','num','had','p.he','p.him','p.his','p.He','p.Him','p.His','k.he','k.him','k.his','k.He','k.Him','k.His'}
def check(id,L):
    for t in L:
        assert t not in seen or len(t)<40,(id,t);seen.add(t)
        bad=[p for p in re.findall(r'\{([^}]*)\}',t) if p not in TOK]+re.findall(r'(?i)hooked up|\b(?:kitchen|knitting|coffee|potato|tomato|paper|book|clock|minute|button|angel|devil|bless\w*|hell)\b',t)
        assert not bad,(id,bad)
# part 6: the seasons a look fits (p spring, s summer, a autumn, w winter; '' = all year), a star when {o} is not there, and the picture for a feast
WHEN={'glance':['psa','','psa','psa','',''],'in_love':['psa*','*','psa*','psa','','psa*'],'courting':['psa','psa','','ps','paw',''],'wed':['']*6,'quarrel':['s','','','','','psa'],'over':['','psa','','psa','','w'],
'made_up':['','','pa','psa','','psa'],'belly':['*','psa*','psa*','*','psa*','*'],'newborn':['psa','','','','paw',''],'grown':['','','','','sa','']}
INVS=['','psa','psa','','psa',''];FEASTS=[['','p2_1',0],['psa','p3_2',1],['','p2_1',0],['','p3_4',0],['psa','p4_3',1],['','p2_1',0]]
LOOKS={};INV=[];FST=[]
SIB={'small':[],'child':[],'teen':[]};VIL={}
out={};cnt=0;used=set();seen=set();ids=set()
for f in sorted(glob.glob('liv*_raw.json')):
    raw=open(f).read()
    if '"pairs": [' in raw: continue          # part 13 is about the animals: animals_src.py
    for a,b in FIX:
        a,b=json.dumps(a,ensure_ascii=False)[1:-1],json.dumps(b,ensure_ascii=False)[1:-1]
        if a in raw: raw=raw.replace(a,b);used.add(a)
    raw=raw.replace('kitchen','cookhouse')  # a Norse farm has no kitchen
    for k,L in json.loads(raw).get('looks',{}).items():
        assert len(L)==len(WHEN[k]);check(('look',k),L);cnt+=len(L)
        LOOKS[k]=[{'t':t,**({'s':w.strip('*')} if w.strip('*') else {}),**({'x':1} if '*' in w else {})} for t,w in zip(L,WHEN[k])]
    if 'weddings' in json.loads(raw):
        X=json.loads(raw)['weddings'];check('invite',X['invite']);cnt+=len(X['invite'])+len(X['feast'])
        INV=[{'t':t,'s':w} for t,w in zip(X['invite'],INVS)]
        for e,(s,p,d) in zip(X['feast'],FEASTS):
            R=[[r['t'],r['text']] for r in e['replies']];assert len(R)==3;check('feast',[e['text']]+sum(R,[]));FST.append({'t':e['text'],'r':R,'s':s,'p':p,'d':d})
    A={}
    for who,K in json.loads(raw).get('again',{}).items():
        if who in('men','women'):A.update({who+'.'+z:v for z,v in K.items()})
        elif who=='siblings':
            for i,e in enumerate(K):
                R=[[r['t'],r['text']] for r in e['replies']];assert len(R)==3;check(('sib',i),[e['text']]+sum(R,[]));SIB[e['age']].append({'t':e['text'],'r':R});cnt+=1
        elif who=='village':
            for e in K:check(('vil',e['who']),[e['text']]);assert e['who'] not in VIL;VIL[e['who']]=e['text'];cnt+=1
        else:A[who]=K
    for who,K in A.items():
        for key,N in K.items():
            assert key in('news','sign','tell','she','guesses','belly','kick','heavy','birth','after'),(who,key)
            for n,L in N.items():
                assert n in'2345',n
                for i,e in enumerate(L):
                    id=f'{who}.{key}.{n}.{i}';ids.add(id)
                    assert len(e['replies'])==3,id
                    for t in[e['text']]+[x for r in e['replies'] for x in(r['t'],r['text'])]:
                        assert t not in seen or len(t)<40,(id,t);seen.add(t)
                        bad=[p for p in re.findall(r'\{([^}]*)\}',t) if p not in TOK]+re.findall(r'(?i)hooked up|\b(?:kitchen|knitting|coffee|potato|tomato|paper|book|clock|minute|button|angel|devil|bless\w*|hell)\b',t)
                        assert not bad,(id,bad)
                    x={'t':e['text'],'r':[[r['t'],r['text']] for r in e['replies']]}
                    if e.get('small'):x['s']=1
                    if id in KIDS:x['k']={'2':1,'3':2}.get(n,3)
                    out.setdefault(who,{}).setdefault(key,{}).setdefault(n,[]).append(x);cnt+=1
assert set(KIDS)<=ids,set(KIDS)-ids
assert len(used)==len(FIX),'a correction was not used'
MORE.update({i:[f'{g}.{z}',f'{g}.{NEAR[z]}'] for g,Z in NATURE.items() for z,v in Z.items() for i in v.split()})
assert all(w in out for v in MORE.values() for w in v)
out['_near']=MORE;out['_sib']=SIB;out['_vil']=VIL;out['_look']=LOOKS;out['_inv']=INV;out['_feast']=FST
json.dump(out,open('tester/liv.json','w'),ensure_ascii=False,separators=(',',':'))
print('liv ok',cnt)
