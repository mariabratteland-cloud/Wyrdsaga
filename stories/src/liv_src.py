"""The second, third, fourth and later child (Mawk 31.12): livN_raw.json from ChatGPT -> tester/liv.json, used by tester/looks.js.
{person: {key: {2..5: [{t text, s only when the youngest is one to four, k how many children aged 2 to 15 must be at home, r [[choice, answer]]}]}}}"""
import json,glob,re
FIX=[('"Is my kitchen going somewhere?"','"Is my house going somewhere?"'),('There is a little snort from the kitchen.','There is a little snort from inside the house.'),
('Your monthly bleeding is late, woke hungry and went straight to the chest','Your monthly bleeding is late. You woke up hungry this morning, and went straight to the chest'),
('Say you are still working it out','Say you think so, but are not quite sure')]
# needs children at home who are old enough to run about and talk
KIDS='''hero.sign.3.1 hero.sign.5.0 hero.sign.5.1 hero.sign.5.2 hero.sign.5.3 hero.sign.5.4 toste.tell.3.1 toste.tell.4.0 toste.tell.4.1 toste.tell.5.0 toste.tell.5.1 toste.tell.5.3 toste.guesses.5.0
toste.belly.4.0 toste.belly.5.0 toste.belly.5.1 toste.kick.2.1 toste.kick.3.0 toste.kick.3.1 toste.kick.4.0 toste.kick.4.1 toste.kick.5.0 toste.kick.5.1 toste.heavy.3.0 toste.heavy.3.1 toste.heavy.4.0 toste.heavy.5.0 toste.heavy.5.1
toste.birth.5.0 toste.after.2.0 toste.after.3.0 toste.after.3.1 toste.after.4.0 toste.after.4.1 toste.after.5.0 toste.after.5.1'''.split()
TOK={'n','child','nth','num','had','p.he','p.him','p.his','p.He','p.Him','p.His','k.he','k.him','k.his','k.He','k.Him','k.His'}
out={};cnt=0;used=set();seen=set()
for f in sorted(glob.glob('liv*_raw.json')):
    raw=open(f).read()
    for a,b in FIX:
        a,b=json.dumps(a,ensure_ascii=False)[1:-1],json.dumps(b,ensure_ascii=False)[1:-1]
        if a in raw: raw=raw.replace(a,b);used.add(a)
    for who,K in json.loads(raw).get('again',{}).items():
        for key,N in K.items():
            assert key in('sign','tell','she','guesses','belly','kick','heavy','birth','after'),(who,key)
            for n,L in N.items():
                assert n in'2345',n
                for i,e in enumerate(L):
                    id=f'{who}.{key}.{n}.{i}'
                    assert len(e['replies'])==3,id
                    for t in[e['text']]+[x for r in e['replies'] for x in(r['t'],r['text'])]:
                        assert t not in seen or len(t)<40,(id,t);seen.add(t)
                        bad=[p for p in re.findall(r'\{([^}]*)\}',t) if p not in TOK]+re.findall(r'(?i)hooked up|\b(?:kitchen|knitting|coffee|potato|tomato|paper|book|clock|minute|button|angel|devil|bless\w*|hell)\b',t)
                        assert not bad,(id,bad)
                    x={'t':e['text'],'r':[[r['t'],r['text']] for r in e['replies']]}
                    if e.get('small'):x['s']=1
                    if id in KIDS:x['k']={'2':1,'3':2}.get(n,3)
                    out.setdefault(who,{}).setdefault(key,{}).setdefault(n,[]).append(x);cnt+=1
assert len(used)==len(FIX),'a correction was not used'
json.dump(out,open('tester/liv.json','w'),ensure_ascii=False,separators=(',',':'))
print('liv ok',cnt)
