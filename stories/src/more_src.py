"""More ways to answer in every scene (Mawk 28.12: not only three choices). Texts: more/m1..m6.py -> tester/more.json. Engine: tester/more.js
An extra choice copies the consequences and the next step of an existing choice (as_), but it has its own text, a tone and sometimes something people remember later (mem)."""
import json,sys,re,collections
R='/mnt/project-files/dnd-spill/design/scenes/';sys.path.insert(0,R+'more')
import m1,m2,m3,m4,m5,m6,m7
S={}
for f in['hearth','hearth2','hearth3','hearth4','hearth5','hearth6','tosteadmired']:
    for s in json.load(open(R+f+'.json'))['scenes']:S[s['id']]=s
O=collections.defaultdict(list);seen=set()
for x in m1.L:
    st=S[x['s']]['steps'][x['k']];c=st['choices'][x['as_']]
    assert x['i']in('talk','do','exp') and x['tone']in('kind','bold','funny','honest','sly'),x
    assert (x['s'],x['k'],x['t']) not in seen,x['t'];seen.add((x['s'],x['k'],x['t']))
    ids={q['id'] for q in S[x['s']]['cast']}
    for a,b in re.findall(r'\{(\w+)\.(\w+)\}',x['t']+x['x']):assert a in ids and b.lower()in('name','he','him','his'),(x['s'],x['k'],a,b)
    y={'k':x['k'],'a':x['as_'],'i':x['i'],'tone':x['tone'],'t':x['t'],'x':x['x']}
    if x.get('mem'):y['mem']=x['mem']
    if x.get('e'):y['e']=x['e']
    if x.get('o'):y['o']=x['o']
    r=c.get('req')
    if r and any(f.endswith('_love') for f in r.get('flags')or[]):y['req']=r
    O[x['s']].append(y)
json.dump(O,open(R+'tester/more.json','w'),ensure_ascii=False)
print(len(m1.L),'extra choices in',len(O),'scenes')
