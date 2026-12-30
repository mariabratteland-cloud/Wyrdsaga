"""How it went with people afterwards in the short stories (idea J, parts 9 and 10). ChatGPT: "endings" in slutt9_raw.json (and slutt10_raw.json): good, okay and bad for every story -> scene.ends in the pack files.
Runs after deeds_src, which reads the marks and the new choices. Which one comes: smallEnd() in tester/hunt.js"""
import json,glob
R='/mnt/project-files/dnd-spill/design/scenes/'
E={e['scene']:e for f in sorted(glob.glob(R+'slutt*_raw.json')) for e in json.load(open(f)).get('endings',[])}
FIX=[('a_cut_of_the_road','okay','Rolf uses one and the drivers use the other','The man at the bar uses one and the drivers use the other')]   # (scene, state, old, new)
for s,k,a,b in FIX:assert E[s][k].count(a)==1,a;E[s][k]=E[s][k].replace(a,b)
n=0
for p in('folktales','everyday','firstmeetings','tostegrave','love','manylovers'):
    d=json.load(open(R+p+'.json'))
    for s in d['scenes']:
        e=E.pop(s['id'],None)
        if e:s['ends']={k:e[k] for k in('good','okay','bad')};n+=1
    json.dump(d,open(R+p+'.json','w'),ensure_ascii=False,indent=1)
assert not E,list(E);print(n,'short stories with three endings')
