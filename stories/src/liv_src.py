"""The second, third, fourth and later child (Mawk 31.12): livN_raw.json from ChatGPT -> tester/liv.json, used by tester/looks.js.
{person: {key: {2..5: [{t text, s only when the youngest is one to four, k how many children aged 2 to 15 must be at home, r [[choice, answer]]}]}}}"""
import json,glob,re
FIX=[('"Is my kitchen going somewhere?"','"Is my house going somewhere?"'),('There is a little snort from the kitchen.','There is a little snort from inside the house.'),
('Your monthly bleeding is late, woke hungry and went straight to the chest','Your monthly bleeding is late. You woke up hungry this morning, and went straight to the chest'),
('a second hungry visitor in a nightshirt','a second hungry visitor in a very long shirt'),
('Say you are still working it out','Say you think so, but are not quite sure')]
# needs children at home who are old enough to run about and talk
KIDS='''hero.sign.3.1 hero.sign.5.0 hero.sign.5.1 hero.sign.5.2 hero.sign.5.3 hero.sign.5.4 toste.tell.3.1 toste.tell.4.0 toste.tell.4.1 toste.tell.5.0 toste.tell.5.1 toste.tell.5.3 toste.guesses.5.0
toste.belly.4.0 toste.belly.5.0 toste.belly.5.1 toste.kick.2.1 toste.kick.3.0 toste.kick.3.1 toste.kick.4.0 toste.kick.4.1 toste.kick.5.0 toste.kick.5.1 toste.heavy.3.0 toste.heavy.3.1 toste.heavy.4.0 toste.heavy.5.0 toste.heavy.5.1
toste.birth.5.0 toste.after.2.0 toste.after.3.0 toste.after.3.1 toste.after.4.0 toste.after.4.1 toste.after.5.0 toste.after.5.1
rurik.tell.5.0 rurik.guesses.5.0 rurik.belly.5.0 rurik.kick.2.0 rurik.kick.3.0 rurik.kick.3.1 rurik.kick.4.0 rurik.kick.5.0 rurik.heavy.4.0 rurik.heavy.5.0 rurik.after.2.0 rurik.after.3.1 rurik.after.4.0 rurik.after.5.0
yusuf.tell.4.0 yusuf.tell.5.0 yusuf.guesses.5.0 yusuf.belly.4.0 yusuf.belly.5.0 yusuf.kick.2.0 yusuf.kick.3.0 yusuf.kick.3.1 yusuf.kick.4.0 yusuf.kick.5.0 yusuf.heavy.3.0 yusuf.heavy.4.0 yusuf.heavy.5.0 yusuf.after.2.0 yusuf.after.3.0 yusuf.after.3.1 yusuf.after.4.0 yusuf.after.5.0
aslak.tell.5.0 aslak.guesses.5.0 aslak.belly.3.0 aslak.belly.5.0 aslak.kick.2.0 aslak.kick.3.0 aslak.kick.3.1 aslak.kick.4.0 aslak.kick.5.0 aslak.heavy.5.0 aslak.birth.4.0 aslak.birth.5.0 aslak.after.2.0 aslak.after.3.0 aslak.after.3.1 aslak.after.4.0 aslak.after.5.0
ylva.she.5.0 ylva.belly.4.0 ylva.belly.5.0 ylva.kick.2.0 ylva.kick.3.0 ylva.kick.3.1 ylva.kick.4.0 ylva.kick.5.0 ylva.heavy.5.0 ylva.birth.5.0 ylva.after.2.0 ylva.after.3.1 ylva.after.5.0
vigdis.she.5.0 vigdis.belly.3.1 vigdis.belly.4.0 vigdis.belly.5.0 vigdis.kick.2.0 vigdis.kick.3.0 vigdis.kick.3.1 vigdis.kick.4.0 vigdis.kick.5.0 vigdis.heavy.4.0 vigdis.heavy.5.0 vigdis.after.2.0 vigdis.after.3.1 vigdis.after.4.0 vigdis.after.5.0
alva.she.5.0 alva.belly.3.1 alva.belly.5.0 alva.kick.2.0 alva.kick.3.0 alva.kick.3.1 alva.kick.4.0 alva.kick.5.0 alva.heavy.5.0 alva.after.2.0 alva.after.3.0 alva.after.3.1 alva.after.4.0 alva.after.5.0'''.split()
TOK={'n','child','nth','num','had','p.he','p.him','p.his','p.He','p.Him','p.His','k.he','k.him','k.his','k.He','k.Him','k.His'}
out={};cnt=0;used=set();seen=set();ids=set()
for f in sorted(glob.glob('liv*_raw.json')):
    raw=open(f).read()
    for a,b in FIX:
        a,b=json.dumps(a,ensure_ascii=False)[1:-1],json.dumps(b,ensure_ascii=False)[1:-1]
        if a in raw: raw=raw.replace(a,b);used.add(a)
    raw=raw.replace('kitchen','cookhouse')  # a Norse farm has no kitchen
    for who,K in json.loads(raw).get('again',{}).items():
        for key,N in K.items():
            assert key in('sign','tell','she','guesses','belly','kick','heavy','birth','after'),(who,key)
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
json.dump(out,open('tester/liv.json','w'),ensure_ascii=False,separators=(',',':'))
print('liv ok',cnt)
