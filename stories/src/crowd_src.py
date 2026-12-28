"""Everybody else in Alder Bay -> hearth6.json. People: crowd_a.py and crowd_b.py. Quests and flirting with people from before: crowd_c.py. Engine: tester/crowd.js"""
import json
import crowd_a,crowd_b
from crowd_c import H,Q,EXTRA,AGAIN
R='/mnt/project-files/dnd-spill/design/scenes/'
N=crowd_a.N
AVA={'human':'human','dwarf':'dwarf','light elf':'light elf'}
old={}
for f in('hearth','hearth2'):
    d=json.load(open(R+f+'.json'));old.update(d.get('talks') or d['town']['talks'])
def person(i):
    if i in EXTRA:return EXTRA[i]
    if i in old:return old[i]['p']
    n=N[i];p=dict(id=i,name=n['name'],gender=n['gender'],age=n['age'],being=n['being'],role=n['role'])
    a,_,b=n['pic'].partition(':')
    if b:p['pv']=[a,b]
    else:p['pic']=a
    return p
def sub(t,p):
    w=p['gender']=='woman'
    for a,b in(('he','she'),('him','her'),('his','her')):
        x=b if w else a;t=t.replace('{p.%s}'%a,x).replace('{p.%s}'%a.capitalize(),x.capitalize())
    return t.replace('{n}',p['name'].split()[0])
def eff(e):
    e=json.loads(json.dumps(e));b=e.pop('people',None)
    if b:e['people']=[{'id':k,'bond':v} for k,v in b.items()]
    return e
out={'pack':'hearth6','scenes':[],'talks':{},'extra_greet':{},'extra_topics':{},'quests':[],'nights':{},'news':{},'crowd':{},'kind':{}}
for i,n in N.items():
    assert i not in old,i
    out['talks'][i]={'p':person(i),'where':[dict(at=a,needs={},**({'part':p} if p else {})) for a,p in n['where']],
      'greet':[{'text':t,'needs':{}} for t in n['greet']],
      'topics':[{'id':f'{i}{k+1}','t':a,'text':b,'needs':{},'effects':{'people':[{'id':i,'bond':6}]}} for k,(a,b) in enumerate(n['topics'])],
      'more':'"Was there anything else?"' if i!='isolf' else 'Isolf waits. He is good at that.'}
for i,x in list(N.items())+list(H.items()):
    p=person(i);assert p['age']=='ancient' or p['age']>=18
    needs=x.get('needs') or {}
    out['crowd'][i]=dict(new=i in N,likes=x['likes'],flirt=x['flirt'],no=x['no'],come=x['come'],needs=needs)
    ag=[tuple(sub(t,p) for t in a) for a in AGAIN];own=(x['ask'],x['yes'],x['nope'])
    asks=[dict(lvl='casual',ask=a,yes=b,no=c) for a,b,c in [own]+ag]+[dict(lvl='love',ask=a,yes=b,no=c) for a,b,c in ag+[own]]
    out['nights'][i]={'bond':18,'needs':{'flags':['ho_flirt_'+i]+needs.get('flags',[]),'not_flags':needs.get('not_flags',[])},'asks':asks}
    out['news'][i]=x['news']
PLACE=dict(home='At home',well='In the village',harbour='At the harbour',hall='In the hall',pasture='On the hill with the sheep',grove='In the grove',mound='At the mound',forest='In the forest')
for q in Q:
    s='ho_q_'+q['i'];f=s+'_on';e=s+'_done';g=q['giver'];ev=q['time']=='evening'
    out['talks'][g]['topics'].insert(0,{'id':'q_'+q['i'],'t':q['ask'],'text':q['start'],'needs':{},'effects':{'flags':[f],'people':[{'id':g,'bond':4}]}})
    out['extra_greet'].setdefault(g,[]).append({'text':q['after'],'once':1,'needs':{'flags':[e]}})
    ch=[]
    for c in q['choices']:
        x={'t':c['t'],'k':c['k'],'win':{'text':c['win'],'effects':{**eff(c['e']),'flags':[e],'log':q['log']}}}
        if c['roll']:x['roll']={'stat':c['roll'][0],'dc':c['roll'][1]};x['lose']={'text':c['lose'],'effects':{**eff(c['le']),'flags':[e],'log':q['log']}};assert c['roll'][0] in'STR DEX CON INT WIS CHA'.split()
        ch.append(x)
    out['scenes'].append({'id':s,'title':q['stitle'],'label':q['label'],'k':'adv','at':q['at'],'who':q['cast'][0],'time':['evening'] if ev else ['morning','midday'],'repeat':False,'adult':False,'where':['village'],'season':[],
      'needs':{'flags':[f],'not_flags':[e],'state':[],'min_age':18},'cast':[person(c) for c in q['cast']],'start':'a','steps':{'a':{'text':q['text'].strip(),'pic':q['pic'],'day':not ev,'choices':ch}}})
    out['quests'].append({'title':q['title'],'start':f,'end':e,'log':q['log'],'steps':[[f,f"{PLACE[q['at']]}, {'in the evening' if ev else 'in the daytime'}: {q['label'][0].lower()+q['label'][1:]}."],[e,q['log']]]})
    out['kind'][s]=q['kind'];out['crowd'][g]['quest']=s
json.dump(out,open(R+'hearth6.json','w'),ensure_ascii=False,indent=1)
print(len(N),'people',len(Q),'quests',len(json.dumps(out).split()),'words')
