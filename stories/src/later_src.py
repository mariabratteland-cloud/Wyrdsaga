"""Parts 6 to 12 of chatgpt_bygd.md: grown children (6, 7), the small stories in the village (8, 9) and work for every trade (10 to 12).
The engine (tester/later.js) was built BEFORE the texts (Mawk 02.01.2027). Save a part as bygdN_raw.json, read it, put corrections in FIX, and run build_all.sh.
Nothing shows in the game for what is not written yet. Everything that is missing or has the wrong form stops the build with a clear message.
Writes tester/later.json + hearth16.json (the whole scenes of the trades)."""
import json,os,re,sys
R='/mnt/project-files/dnd-spill/design/scenes/'
SRC=sys.argv[1] if len(sys.argv)>1 else R                 # the test runs it on sample files
OUT=sys.argv[2] if len(sys.argv)>2 else R
FIX=[]                                                    # (part, 'old', 'new')
CLASH={}                                                  # story: [('old','new')], only when it is played in Alder Bay
RAW={n:open(f'{SRC}bygd{n}_raw.json').read() for n in range(6,13) if os.path.exists(f'{SRC}bygd{n}_raw.json')}
for n,a,b in FIX:
    assert RAW[n].count(a)==1,(n,a,RAW[n].count(a));RAW[n]=RAW[n].replace(a,b)
D={n:json.loads(t) for n,t in RAW.items()}
TR=['bold','kind','clever','funny','stubborn','quiet'];JOB=['smith','ship','sea','sheep','farm','hall','healer','song'];AT={'home','well','harbour','hall','pasture','grove','mound','forest','lake'}
bad=[]
def need(c,*t):
    if not c:bad.append(' '.join(map(str,t)))
txt=lambda x:x if isinstance(x,str) else (x or {}).get('text','')
def reps(x):                                              # three answers: [{t, text, how or mark}]
    return [dict(t=r.get('t') or r.get('label'),text=r['text'],how=r.get('how') or ('side' if (r.get('mark') or 0)<0 else 'mend' if (r.get('mark') or 1)>0 else 'leave'),mark=r.get('mark'),thread=r.get('thread')) for r in (x or [])]
def talk3(x,w):
    o={'text':txt(x),'replies':reps(x.get('replies') if isinstance(x,dict) else None)};need(o['text'] and len(o['replies'])==3,w,'needs a text and three replies');return o
L3=lambda x:[txt(y) for y in (x if isinstance(x,list) else [x])] if x else []
def bykey(x,k):return x if isinstance(x,dict) else {y[k]:y for y in x}
OUTD={'kid':None,'tales':[],'jobs':[]}
if 6 in D or 7 in D:
    K=OUTD['kid']={'trades':{},'party':{},'love':{},'scenes':[],'grand':{}}
    if 6 in D:
        T=bykey(D[6]['trades'],'id' if isinstance(D[6]['trades'],list) and 'id' in D[6]['trades'][0] else 'trade')
        for j in JOB:
            need(j in T,'trade',j)
            if j in T:x=T[j];K['trades'][j]={'choose':talk3(x['choose'],j+' choose'),'learn':txt(x['learn']),'master':txt(x['master']),'meet':L3(x['meet'])};need(len(K['trades'][j]['meet'])==3,j,'meet')
        P=bykey(D[6]['party'],'trait')
        for t in TR:
            need(t in P,'party',t)
            if t in P:K['party'][t]={k:(txt(P[t][k]) if k in('yes','danger','people','bye') else L3(P[t][k])) for k in('yes','road','danger','people','win','fail','bye')}
        K['scenes']+=D[6]['scenes']
    if 7 in D:
        V=D[7].get('traits') or D[7].get('love') or D[7]
        V=bykey(V,'trait')
        for t in TR:
            need(t in V,'love',t)
            if t in V:x=V[t];K['love'][t]={'sign':txt(x['sign']),'tells':talk3(x['tells'],t+' tells'),'asks':talk3(x['asks'],t+' asks'),'heart':txt(x['heart'])}
        G=D[7]['grand']
        if isinstance(G,list):
            f=lambda a:'baby' if a in('baby','0-2') else 'small' if str(a)[0] in'3s' else 'big';H={}
            for x in G:H.setdefault(f(str(x.get('age') or x.get('group'))),[]).append(txt(x))
            G=H
        else:G=dict(zip(('baby','small','big'),[L3(v) for v in G.values()]))
        K['grand']=G;need(all(len(G.get(k,[]))==4 for k in('baby','small','big')),'grand')
        K['scenes']+=D[7]['scenes']
    want=(['ho_kid_proud','ho_kid_wrong','ho_kid_quarrel','ho_kid_home'] if 6 in D else [])+(['ho_kid_wedding','ho_kid_house','ho_kid_first','ho_kid_alone'] if 7 in D else [])
    need(sorted(s['id'] for s in K['scenes'])==sorted(want),'kid scenes',[s['id'] for s in K['scenes']])
ALL={}
for p in('folktales','everyday','love','firstmeetings','manylovers'):
    for s in json.load(open(R+p+'.json'))['scenes']:ALL[s['id']]=(p,s)
for n in(8,9):
    for x in (D[n].get('stories') or D[n].get('tales') or D[n]['scenes']) if n in D else []:
        i=x['scene'];need(i in ALL,'story',i);need(x['at'] in AT,i,'at',x['at']);need(x['part'] in('day','evening','any'),i,'part',x['part']);need(x['label'] and x['way_in'] and x['way_home'],i,'texts')
        A=x['after'];need(set(A)=={'good','okay','bad'} and all(a['who'] and a['text'] for a in A.values()),i,'after')
        if x.get('clash') and i not in CLASH:print('CLASH',i,json.dumps(x['clash'],ensure_ascii=False))
        if i in ALL:
            for a,b in CLASH.get(i,[]):need(a in json.dumps(ALL[i][1],ensure_ascii=False),i,'clash text not found',a)
        OUTD['tales'].append({**{k:x[k] for k in('scene','at','part','who','label','way_in','way_home','after')},'fix':CLASH.get(i,[]),'love':ALL.get(i,('',))[0] in('love','firstmeetings','manylovers')})
SC=[]
for n in(10,11,12):
    for x in (D[n].get('jobs') or D[n].get('classes') or D[n].get('work')) if n in D else []:
        c=x['class'];need(x['at'] in AT and x['part'] in('day','evening','any') and x['stat'] in('STR','DEX','CON','INT','WIS','CHA') and x['pay'] in('food','silver','hp','friends'),c,'fields');need(len(x['good'])==3 and len(x['poor'])==2,c,'days')
        s=x['scene'];need(re.match('ho_job_',s['id']) and s.get('at') in AT,c,'scene');s['cls']=c;s.setdefault('label',s['title']);s.setdefault('k','do');SC.append(s)
        OUTD['jobs'].append({**{k:x[k] for k in('class','l','at','part','s','stat','pay','who')},'good':L3(x['good']),'poor':L3(x['poor'])})
if bad:sys.exit('NOT RIGHT YET:\n'+'\n'.join(bad))
json.dump(OUTD,open(OUT+('tester/' if OUT==R else '')+'later.json','w'),ensure_ascii=False)
json.dump({'pack':'hearth16','scenes':SC,'talks':{},'quests':[],'extra_greet':{},'extra_topics':{},'facts':{},'kind':{s['id']:'work' for s in SC}},open(OUT+'hearth16.json','w'),ensure_ascii=False)
print(len(OUTD['jobs']),'trades,',len(OUTD['tales']),'small stories, grown children:',bool(OUTD['kid']))
