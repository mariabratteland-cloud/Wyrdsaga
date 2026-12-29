"""Dialogue for each person, written by ChatGPT (dialog2_raw.json and later) + the corrections in dialog_fix.py.
greet and topics -> hearth10.json (joined to the town by build_tester.py), life and baby -> life/dialogN.json (read by lives_src.py)"""
import json,re,glob
try: from dialog_fix import FIX
except ImportError: FIX=[]
TOWN={}
for f in ['hearth.json']+[f'hearth{n}.json' for n in range(2,10)]: TOWN.update({k:v['p'] for k,v in json.load(open(f)).get('town',{}).get('talks',{}).items()} if f=='hearth.json' else {k:v['p'] for k,v in json.load(open(f)).get('talks',{}).items()})
WOMAN={'sign','denies','tells_you','tells_friend','not_told'};MAN={'told_glad','told_afraid','guesses','father_by_other','does_not_know'};BOTH={'belly','kick','heavy','birth','after'}
HELPS={'hallgerd':[5,6,1,7],'groa':[2,6,7,5],'oddveig':[4,5,7,6],'bergny':[1,4,7,7],'frigg':[99]*4,'eir':[99]*4}   # the month of the pregnancy each text fits from
LIFE={'in_love','courting','hooked','wed','quarrel','over','newborn'}
# the gods: where each greeting fits (the fourth is a dream), and what needs snow
R_,HALL,SEA=['forest','pasture','well','grove','mound','harbour'],'hall',['harbour','well']
GODPLACE={'odin':(R_,HALL,R_),'thor':(R_,R_,HALL),'loki':('forest',HALL,None),'freyr':(R_,R_,R_),'njord':(R_,HALL,'harbour'),'heimdall':(R_,HALL,None),'bragi':(HALL,R_,HALL),'freyja':(R_,HALL,None),'skadi':(R_,HALL,R_),'gefjon':(R_,HALL,R_),'frigg':(HALL,R_,HALL),'eir':(HALL,R_,HALL)}
NEEDS={'dg_skadi_1':{'season':'winter'},'dg_skadi_2':{'season':'winter'},'dg_thor_1':{'at':R_},'dg_freyr_1':{'at':R_},'dg_freyr_2':{'at':R_},'dg_freyr_3':{'at':HALL},'dg_gefjon_1':{'at':R_},'dg_gefjon_2':{'at':HALL},'dg_loki_1':{'at':HALL},'dg_loki_3':{'at':HALL},'dg_odin_1':{'at':HALL},'dg_odin_3':{'at':HALL},'dg_thor_3':{'at':HALL},'dg_heimdall_1':{'at':R_},'dg_heimdall_3':{'at':R_},'dg_njord_3':{'at':R_},'dg_bragi_1':{'at':HALL},'dg_bragi_2':{'at':HALL},'dg_bragi_3':{'at':HALL},'dg_freyja_1':{'at':HALL},'dg_frigg_1':{'at':HALL},'dg_frigg_2':{'at':R_},'dg_frigg_3':{'at':HALL},'dg_eir_1':{'at':HALL},'dg_eir_2':{'at':HALL}}
dreams={}
from crowd_g import MATCH,both
# the beings (part 14)
from beings_src import PLACE_,NODREAM,NEEDS as BN,HELPS as BH
BEING=set(PLACE_);NEEDS.update(BN);HELPS.update(BH)
greet,topics,ids={},{},set()
for f in sorted(glob.glob('dialog*_raw.json'),key=lambda x:int(re.search(r'\d+',x)[0])):
    d=json.load(open(f))
    if 'people' not in d: continue
    n=re.search(r'\d+',f)[0];life={}
    raw=json.dumps(d,ensure_ascii=False)
    for who,a,b in FIX:
        a,b=json.dumps(a,ensure_ascii=False)[1:-1],json.dumps(b,ensure_ascii=False)[1:-1]
        if who==n: assert raw.count(a)==1,(n,a,raw.count(a));raw=raw.replace(a,b)
    PP={}
    for who,v in json.loads(raw)['people'].items():
        if who in MATCH:   # a woman and a man with the same words; the baby texts differ
            t=both(who,{a:b for a,b in v.items() if a!='baby'})
            for k,x in t.items():
                w=k.endswith('_w');b=v.get('baby',{}).get('woman' if w else 'man')
                for tp in x['topics']:tp['id']+=k[-2:]
                if b:x['baby']=both(who,b)[k]
                elif 'life' in x:x['life'].pop('newborn',None)   # too old to have a child
                PP[k]=x
        else:PP[who]=v
    for who,v in PP.items():
        assert who in TOWN,(f,who)
        w=TOWN[who]['gender']=='woman';bond=lambda x:{'needs':{'bond':{who:x['bond']}} if x.get('bond') else {}}
        greet[who]=greet.get(who,[])+[{'text':g['text'],**bond(g)} for g in v.get('greet',[])]
        if who in GODPLACE:
            G=greet[who];dreams[who]=G.pop()['text'];assert len(G)==3 and 'dream' in dreams[who],who
            for x,at in zip(G,GODPLACE[who]):
                if at:x['needs']={**x['needs'],'at':at}
        if who in BEING:
            G=greet[who]
            if who not in NODREAM:dreams[who]=G.pop()['text'];assert 'dream' in dreams[who],who
            assert len(G)==len(PLACE_[who]),who
            for x,at in zip(G,PLACE_[who]):
                if at:x['needs']={**x['needs'],'at':at}
        for t in v.get('topics',[]):
            assert t['id'] not in ids,t['id'];ids.add(t['id'])
            topics.setdefault(who,[]).append({'id':t['id'],'t':t['t'],'text':t['text'],'needs':{**bond(t)['needs'],**NEEDS.get(t['id'],{})},'effects':{'people':[{'id':who,'bond':7 if who in GODPLACE or who in BEING else 3}]}})
        L={**v.get('life',{}),**v.get('baby',{})}
        assert set(v.get('baby',{}))<=BOTH|(WOMAN if w else MAN),(who,set(v['baby']))
        assert set(v.get('life',{}))<=LIFE,who
        # Toste never loves, marries or has children with anybody but the hero (Mawk 28.12)
        if who=='toste': L={k:X for k,X in L.items() if k not in LIFE|{'father_by_other','does_not_know'}}
        for k,X in L.items():
            for t in X:
                bad=[p for p in re.findall(r'\{([^}]*)\}',t) if p not in('o','child','o.he','o.him','o.his','o.He','o.Him','o.His')];assert not bad,(who,k,bad)
                if '{child}' in t: assert k in('newborn','after'),(who,k)
        if v.get('helps'):
            assert len(HELPS[who])==len(v['helps']),who
            L['helps']=[{'m':m,'text':t} for m,t in zip(HELPS[who],v['helps'])]
        if L: life[who]=L
    json.dump(life,open(f'life/dialog{n}.json','w'),ensure_ascii=False,indent=0)
json.dump({'pack':'hearth','scenes':[],'extra_greet':greet,'extra_topics':topics,'dreams':dreams},open('hearth10.json','w'),ensure_ascii=False,indent=0)
print('dialog ok',len(greet),'people',len(ids),'topics')
