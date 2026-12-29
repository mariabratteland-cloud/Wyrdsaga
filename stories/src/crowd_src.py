"""Everybody else in Alder Bay -> hearth6.json. People: crowd_a.py and crowd_b.py. Quests and flirting with people from before: crowd_c.py. Engine: tester/crowd.js"""
import json
import crowd_a,crowd_b
VILLAGE=len(crowd_a.N)
import crowd_d,crowd_e,crowd_f,crowd_g
from gods_src import LOVE,HELP
import beings_src
from crowd_c import H,Q,EXTRA,AGAIN
import crowd_love
crowd_love.L.update(LOVE);crowd_love.L.update(beings_src.LOVE);crowd_love.L.update(crowd_f.LOVE);crowd_love.L.update(crowd_g.LOVE);crowd_love.SKIP.update({k:[0,1,2] for k in LOVE})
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
# greetings that only fit one place, or only before or after something has happened: (who, number of the greeting)
GN={('sindri',0):{'at':'hall'},('svala',1):{'at':'hall'},('halla',0):{'at':'pasture'},('brenna',2):{'at':'forest'},('myrk',2):{'at':'hall'},
 ('eyvind',0):{'flags':['ho_q_swarm_done']},('eilif',0):{'not_flags':['ho_q_dream_done']},('eilif',1):{'not_flags':['ho_q_dream_done']}}
for i,n in N.items():
    assert i not in old,i
    out['talks'][i]={'p':person(i),'where':[dict(at=a,needs={},**({'part':p} if p else {})) for a,p in n['where']],
      'greet':[{'text':t,'needs':GN.get((i,k),{})} for k,t in enumerate(n['greet'])],
      'topics':[{'id':f'{i}{k+1}','t':a,'text':b,'needs':{'not_flags':['ho_q_dream_done']} if (i,k)==('eilif',1) else {},'effects':{'people':[{'id':i,'bond':6}]}} for k,(a,b) in enumerate(n['topics'])],
      'more':'"Was there anything else?"' if i!='isolf' else 'Isolf waits. He is good at that.'}
for i,h in HELP.items():
    out['talks'][i]={'p':dict(id=i,name=h['name'],gender='woman',age='ancient',being='god',role=h['role'],pv=['face',h['pic']]),'where':[dict(at=a,needs={},part=p) for a,p in h['where']],'greet':[],'topics':[],'more':'"Was there anything else?"'}
for i,h in beings_src.HELP.items():
    out['talks'][i]={'p':dict(id=i,age='ancient',**{k:h[k] for k in('name','gender','being','role','pv')}),'where':[dict(at=a,needs={},**({'part':p} if p else {})) for a,p in h['where']],'greet':[],'topics':[],'more':'"Was there anything else?"'}
for i,x in list(N.items())+list(H.items()):
    p=person(i);assert p['age']=='ancient' or p['age']>=18
    needs=x.get('needs') or {}
    wait={'eilif':dict(flag='ho_q_dream_done',why='Eilif cannot leave his post. Nobody has come to relieve him for six hundred years')}.get(i)
    out['crowd'][i]=dict(new=i in N,likes=x['likes'],flirt=x['flirt'],no=x['no'],come=x['come'],needs=needs,**({'wait':wait} if wait else {}),**({'come2':dict(flag='ho_q_mother_done',text='"I still like to hear a door close behind me," says Rannulf. He looks towards his mother\'s house. "But she can hear through three walls. Do you know somewhere quiet?" You find an empty hay barn, with a real door. He closes it himself. He opens it and closes it again. "Listen to that," says Rannulf.')} if i=='rannulf' else {}))
    ag=[tuple(sub(t,p) for t in a) for a in AGAIN];own=(x['ask'],x['yes'],x['nope'])
    # nobody says the same thing twice: their own words first, and the shared ones that fit them are divided between the two levels
    r=[ag[(k+len(out['nights']))%3] for k in range(3) if (k+len(out['nights']))%3 not in crowd_love.SKIP.get(i,[])]
    asks=[dict(lvl='casual',ask=a,yes=b,no=c) for a,b,c in [own]+r[::2]]+[dict(lvl='love',ask=a,yes=b,no=c) for a,b,c in [crowd_love.L[i]]+r[1::2]]
    out['nights'][i]={'bond':18,'needs':{'flags':['ho_flirt_'+i]+needs.get('flags',[])+([wait['flag']] if wait else []),'not_flags':needs.get('not_flags',[])},'asks':asks}
    out['news'][i]=x['news']
PLACE=dict(home='At home',well='In the village',harbour='At the harbour',hall='In the hall',pasture='On the hill with the sheep',grove='In the grove',mound='At the mound',forest='In the forest',lake='At Reed Lake')
for q in Q:
    s='ho_q_'+q['i'];f=s+'_on';e=s+'_done';g=q['giver'];ev=q['time']=='evening'
    out['talks'][g]['topics'].insert(0,{'id':'q_'+q['i'],'t':q['ask'],'text':q['start'],'needs':{'heard':['kolbein1']} if q['i']=='eye' else {},'effects':{'flags':[f],'people':[{'id':g,'bond':4}]}})
    out['extra_greet'].setdefault(g,[]).append({'text':q['after'],'once':1,'needs':{'flags':[e],**({'not_flags':['ho_fire_home']} if q['i']=='fire' else {})}})
    ch=[]
    for c in q['choices']:
        x={'t':c['t'],'k':c['k'],'win':{'text':c['win'],'effects':{**eff({a:b for a,b in c['e'].items() if a not in('log','flag')}),'flags':[e]+([c['e']['flag']] if 'flag' in c['e'] else []),'log':c['e'].get('log',q['log'])}}}
        if c['roll']:x['roll']={'stat':c['roll'][0],'dc':c['roll'][1]};x['lose']={'text':c['lose'],'effects':{**eff(c['le']),'flags':[e],'log':q['log']}};assert c['roll'][0] in'STR DEX CON INT WIS CHA'.split()
        ch.append(x)
    out['scenes'].append({'id':s,'title':q['stitle'],'label':q['label'],'k':'adv','at':q['at'],'who':q['cast'][0],'time':['evening'] if ev else ['morning','midday'],'repeat':False,'adult':False,'where':['village'],'season':[],
      'needs':{'flags':[f],'not_flags':[e],'state':[],'min_age':18},'cast':[person(c) for c in q['cast']],'start':'a','steps':{'a':{'text':q['text'].strip(),'pic':q['pic'],'day':not ev,'choices':ch}}})
    out['quests'].append({'title':q['title'],'start':f,'end':e,'log':q['log'],'steps':[[f,f"{PLACE[q['at']]}, {'in the evening' if ev else 'in the daytime'}: {q['label'][0].lower()+q['label'][1:]}."],[e,q['log']]]})
    out['kind'][s]=q['kind'];out['crowd'][g]['quest']=s
json.dump(out,open(R+'hearth6.json','w'),ensure_ascii=False,indent=1)
print(len(N),'people',len(Q),'quests',len(json.dumps(out).split()),'words')
