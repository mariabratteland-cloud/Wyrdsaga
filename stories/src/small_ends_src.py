"""How it went with people afterwards in the short stories (idea J, parts 9 and 10). ChatGPT: "endings" in slutt9_raw.json (and slutt10_raw.json): good, okay and bad for every story -> scene.ends in the pack files.
Runs after deeds_src, which reads the marks and the new choices. Which one comes: smallEnd() in tester/hunt.js"""
import json,glob,re
R='/mnt/project-files/dnd-spill/design/scenes/'
E={e['scene']:e for f in sorted(glob.glob(R+'slutt*_raw.json')) for e in json.load(open(f)).get('endings',[])}
FIX=[('a_cut_of_the_road','okay','Rolf uses one and the drivers use the other','The man at the bar uses one and the drivers use the other'),
 ('room_for_a_chair','okay','The seat with your mark on it spends','The little guest stool spends')]   # (scene, state, old, new)
for s,k,a,b in FIX:assert E[s][k].count(a)==1,a;E[s][k]=E[s][k].replace(a,b)
# a no, a friendship or a goodbye is never weighed at all (the mark goes away); the couple who part hear no page about the couple
NO=re.compile(r"^(Say no\b|Say you (only want|want to stay lovers|cannot|would rather|will not stay|have changed|want a share|want no part|want to work|want a different|came to ask for friend)|Decline|Refuse (the (proposal|coat)|to promise)|Say the marriage no longer|End the affair|Leave (the cloth plain|all courtship)|Admit you cannot promise|Give a final no|Say goodbye as friends|Say yes to a dance and nothing|Bow and let another|Change your answer|Ask to wait until|Ask the workers for a season|Put the ceremony on hold|Keep the betrothal and wait|Tell \{hald.him\} you need|Share the bread and leave|Thank \{skar.him\}|Give back the boats|Ask for a kiss and leave|Ask to stay awake|Choose your many loves)")
NONE={('the_warm_side','ask_apart')}
no=[]
n=0
for p in('folktales','everyday','firstmeetings','tostegrave','love','manylovers'):
    d=json.load(open(R+p+'.json'))
    for s in d['scenes']:
        e=E.pop(s['id'],None)
        if p in('love','manylovers'):
            for st in s['steps'].values():
                for c in st.get('choices',[]):
                    if not c.get('mark') and NO.search(c['t']):c.pop('mark',None);no.append(c['t'])
                    for w in('win','lose'):
                        if c.get(w) and any((s['id'],f) in NONE for f in c[w].get('effects',{}).get('flags',[])):c[w]['quiet']=1
        if e:   # the tempting one never stands last (mixBad in deeds.js)
            for st in s['steps'].values():
                for c in st.get('choices',[]):
                    if (c.get('mark')or 0)<0:c['bad']=1
        if e:s['ends']={k:e[k] for k in('good','okay','bad')};n+=1
    json.dump(d,open(R+p+'.json','w'),ensure_ascii=False,indent=1)
assert not E,list(E);print(n,'short stories with three endings;',len(no),'times a no that is not weighed')
