"""The magic animals (idea I, 31.12). ChatGPT: liv7_raw.json to liv12_raw.json ("animals" and "scenes") -> hearth13.json (scenes, talks, quests) and tester/animals.json, read by tester/animals.js.
Their ids are an_raven, an_owl ... and their flags ho_an_... (only ho_ is saved). A NEW ANIMAL: add it to META, and to DRAWN in mood_src/mix/people.py (all twelve are there already).
Those who are always animals are friends, never anything else. RETURNS, the roads and the quest lines are written by Claude."""
import json,glob,re
ANI='raven owl fox wolf deer brown_bear white_bear swan spider'.split()
FIX=[('"She\'s just here," you whisper.','"She\'s awake," you whisper.')]
# day: from which day they can be met. at: where they are when they do not live with you. part: day or evening. st: what a child with their gift helps the hero with. fa: where each fight text fits
META={
'raven':dict(day=3,at=['well','harbour','pasture'],part='day',st=['PER','INT'],aka='raven',label='A raven who trades in secrets',meet='raven',
 fa=['','forest pasture','harbour','forest pasture'],
 q=['The Short End of the Stick','Skrafa has found out something about a cloth seller. Go to the village in the daytime.','You and Skrafa have dealt with the cloth seller.'],
 back=['Something lands on the gatepost and shakes the salt out of its feathers. "Both," says Skrafa.\n\n"Both what?"\n\n"Both ends have teeth." She has a scale as big as a plate with her, and puts it down in front of you. "I counted them from the inside. Now it\'s your turn. What has happened here?" You tell her everything. She only interrupts eleven times.',
  'You find a white pebble in your shoe. You are quite sure that it wasn\'t there last night.\n\n"The post was too far away," says Skrafa from the roof. "And I wanted to see your face." She hops down to the edge. "The islands were full of news, and there was nobody there worth telling it to. Sit down. This is going to take all morning."']),
'owl':dict(day=6,at=['forest','grove','pasture'],part='evening',st=['DEX','WIS'],aka='great eagle owl|owl',label='A very old owl with marks like runes',meet='great eagle owl',
 fa=['','forest pasture','harbour','forest'],
 q=['The Road That Walks at Night','Something is wrong with the old road. Go to the forest path in the evening.','You and Kveldrun have followed the road to the sea.'],
 back=['You wake up before it is light, and don\'t know why. It is perfectly quiet outside. Then you understand that it is quiet in a way you know.\n\n"The last goose found somebody to fly beside," says Kveldrun when you open the door. She is sitting on her branch, as if she had never been away. "Was it a long journey?" you ask. "You\'ve moved the bench," says the owl. "I like it better there."',
  'There is a small grey feather on the step, soft as breath. It is far too small to be hers.\n\n"She let me have it," says Kveldrun above you. "She caught her first vole. She was so surprised that she apologised to it." You ask if the young ones will manage without her. "The lichen is just where I left it," she says, and shuts her eyes. "Thank you."'])}
R='/mnt/project-files/dnd-spill/design/scenes/'
BERGNY=next(c for s in json.load(open(R+'hearth.json'))['scenes'] for c in s['cast'] if c['id']=='bergny' and c.get('name'))
WORDS=re.compile(r'(?i)hooked up|\b(?:kitchen|knitting|coffee|potato\w*|tomato\w*|paper|clock|minutes?|button|angels?|devil|hell|okay|chimney)\b')
fl=lambda f:'ho_'+f if re.match(r'(good_|okay_|bad_)?an_',f) else f
pid=lambda i:'an_'+i if i in ANI else i
def eff(e):
    e=dict(e or {})
    for k in('flags','drop'):
        if e.get(k):e[k]=[fl(f) for f in e[k]]
    if e.get('qend'):e['qend']=fl(e['qend'])
    if e.get('people'):e['people']=[{**p,'id':pid(p['id'])} for p in e['people']]
    return e
def choice(c):
    c={k:v for k,v in c.items() if v is not None and k!='thread'}
    if c.get('mark') is None:c.pop('mark',None)
    for w in('win','lose'):
        if c.get(w):c[w]={**c[w],'effects':eff(c[w].get('effects'))}
    return c
raws=[];used=set()
for f in sorted(glob.glob(R+'liv*_raw.json')):
    t=open(f).read()
    if '"animals": {' not in t:continue
    for a,b in FIX:
        a,b=json.dumps(a,ensure_ascii=False)[1:-1],json.dumps(b,ensure_ascii=False)[1:-1]
        if a in t:t=t.replace(a,b);used.add(a)
    raws.append(json.loads(t))
assert len(used)==len(FIX)
scenes=[];talks={};quests=[];data={};ids=set()
for D in raws:
    P={}
    for s in D['scenes']:
        a=re.match(r'an_(\w+)_(meet|trust|quest|farm|change)$',s['id'])
        assert a and a[1] in META,s['id'];k,kind=a[1],a[2];M=META[k];me='an_'+k;assert s['id'] not in ids;ids.add(s['id'])
        cast=[]
        for c in s['cast']:
            if c['id']=='bergny':cast.append(BERGNY);continue
            assert c['id']==k,c
            p={**c,'id':me,'age':'ancient' if c.get('age')=='ancient' else c.get('age','ancient'),'fixed':1};P[k]=p
            cast.append({**p,'aka':[x+'=A '+M['meet'] if kind=='meet' else x+'='+p['name'] for x in M['aka'].split('|')]})
        n=s['needs'];n={'flags':[fl(f) for f in n['flags']],'not_flags':[fl(f) for f in n['not_flags']]}
        if kind=='meet':n['day']=M['day']
        else:n['after']={'an_%s_%s'%(k,{'trust':'meet','quest':'trust','farm':'quest','change':'trust'}[kind]):{'trust':3,'quest':4,'farm':5,'change':3}[kind]}
        st={}
        for i,x in s['steps'].items():
            def one(y):
                y={**y,'choices':[choice(c) for c in y['choices']]}
                if kind=='farm' and y.get('pic')=='p1_1':y['pic']='p1_2'     # out in the yard, not by the fire
                if y.get('flag'):y['flag']=fl(y['flag'])
                return y
            y=one(x)
            if x.get('alt'):y['alt']=[one(z) for z in x['alt']]
            st[i]=y
            for z in[y]+y.get('alt',[]):
                assert len(z['choices'])>=3,(s['id'],i)
                assert not z['choices'][-1].get('bad') and z['choices'][-1].get('mark',0)>=0,(s['id'],i)
                for c in z['choices']:assert c['win'].get('next') in(None,*s['steps']),(s['id'],i)
        t={**{x:s[x] for x in('id','title','label','k','at','repeat','adult','where','season','time','start')},'who':me,'needs':n,'cast':cast,'steps':st}
        b=WORDS.findall(json.dumps(t));assert not b,(s['id'],b);scenes.append(t)
    for k,A in D['animals'].items():
        M=META[k];me='an_'+k;p={**P[k],'role':M['label'],'aka':[x+'='+P[k]['name'] for x in M['aka'].split('|')]}
        b=WORDS.findall(json.dumps(A));assert not b,(k,b)
        need=lambda b:{'bond':{me:b}} if b else {}
        tops=[{'id':t['id'],'t':t['t'],'text':t['text'],'repeat':False,'needs':need(t['bond']),'effects':{'people':[{'id':me,'bond':5}],'xp':5}} for t in A['topics']]
        met={'flags':['ho_an_%s_meet_done'%k]}
        talks[me]={'p':p,'where':[{'at':at,**({'part':M['part']} if at!='home' else {}),'needs':met} for at in M['at']+['home']],'greet':[{'text':g['text'],'needs':need(g['bond'])} for g in A['greet']],'topics':tops,
         'more':'"Is there anything else?" asks %s.'%p['name']}
        quests.append({'title':M['q'][0],'start':'ho_an_%s_trust_done'%k,'end':'ho_an_%s_quest_done'%k,'steps':[['ho_an_%s_trust_done'%k,M['q'][1]],['ho_an_%s_quest_done'%k,M['q'][2]]]})
        assert len(A['fight'])==4==len(M['fa']) and len(A['hero_child'])==3 and len(A['goodbye'])==2==len(M['back'])
        data[me]={'at':M['at'],'part':M['part'],'st':M['st'],'fight':[{'t':t,'at':w} for t,w in zip(A['fight'],M['fa'])],'farm':A['farm'],'kid':A['hero_child'],'gift':A['gift'],'bye':A['goodbye'],'back':M['back'],**({'love':A['love']} if A.get('love') else {})}
# ---- trouble on the road: once in a while, when the hero has an animal for a friend. (choice, kind, stat, dc, win, effects, lose, effects)
def road(id,title,label,at,time,pic,text,end,C):
    ch=[{'t':t,'k':k,**({'roll':{'stat':r[0],'dc':r[1]}} if r else {}),'win':{'text':w,'effects':e},**({'lose':{'text':l,'effects':le}} if l else {})} for t,k,r,w,e,l,le in C]
    scenes.append({'id':'an_road_'+id,'title':title,'label':label,'k':'adv','at':at,'repeat':True,'adult':False,'where':['village'],'season':[],'time':time,'start':'a','needs':{'flags':['ho_start_done']},'cast':[],'steps':{'a':{'pic':pic,'day':time!=['evening'],'text':text,'choices':ch}}});data.setdefault('_road',{})[id]=end
road('forest','The Toll Road','There is a tree across the path that was not there yesterday','forest',['evening'],'p5_1','There is a birch across the path. It wasn\'t there yesterday. When you bend down to look at it, two men step out from behind the spruces. One of them has an axe.\n\n"Good evening," he says. "This is a toll road."\n\n"Since when?" you ask.\n\nHe looks at the birch. "Since we got that thing down. It took us all day, so it isn\'t going to be cheap."',
'When it is over, the two men are running, each in a different direction. They have left their purse on the birch. There are three pieces of silver in it, and a very bad drawing of a toll road.',[
('Lift the birch, and swing it round','do',('STR',12),'You get your shoulder under the top end and push. The whole tree turns, slowly and with great dignity, and sweeps both men into a ditch. "It took us all DAY," says a voice from down there. They pay you two pieces of silver to go away.',{'xp':15,'silver':2},'You get the tree halfway up. It comes down again on your own foot. The two men wait politely until you have finished saying what you have to say, and then they take your toll.',{'hp':-2,'silver':-2,'xp':5}),
('Ask what the jarl gets of the toll','talk',('CHA',12),'"The jarl?" says the man with the axe. You ask who keeps the tally for him, and what he said when he gave them leave. They look at each other for a long time. "We were only resting," says the other one. When you walk on, they are trying to put the birch back up.',{'xp':15},'"Half," says the man at once. You hadn\'t thought that he would have an answer. He holds out his hand. "And the other half is for the tree."',{'silver':-3,'xp':5}),
('Pay two silver, and climb over','do',None,'They help you across, and one of them holds your cloak so that it won\'t get caught. "Mind the branch," he says. As robberies go, it is very well done.',{'silver':-2},None,None)])
road('harbour','The Wrong Boat','Somebody is loading a boat without a proper light','harbour',['evening'],'p4_3','Somebody is loading a boat by the light of a very small lamp. You know the sacks. They belong to your neighbours.\n\nA man with a spear comes towards you along the pier. "You haven\'t seen anything," he says.\n\n"Yes, I have," you say. You hadn\'t planned to say it aloud. Behind him a second man puts down a sack, and picks up an axe.',
'When it is over, the boat is far out in the bay with nobody\'s grain in it. The sacks are standing in a row on the pier. In the morning your neighbours count them twice, and leave a cheese and a little silver on your step.',[
('Cut the rope, and let the boat drift','do',('DEX',12),'You are past the spear before he has turned it round. One cut, one good push with your foot, and the boat slides out without anybody in it. The two men look at you. Then they look at the boat, and jump in after it. The sacks are still on the pier. Your neighbours pay you with a ham and two pieces of silver.',{'xp':15,'silver':2,'food':1},'The rope is thicker than it looked. You are still sawing when the shaft of the spear finds your ribs, and you sit down in cold water with a splash that wakes the harbour. The men get away with half the sacks. The other half they drop.',{'hp':-3,'xp':5}),
('Wake the whole harbour','talk',('CHA',11),'"FREE ALE!" you shout. It is the one thing that always works. Doors open all along the shore. Twenty people in their shirts come out onto the pier, and the two men suddenly find that they are holding somebody else\'s barley.',{'xp':15,'renown':1},'You shout, and one single window opens. "Do you know how late it is?" says a voice, and shuts it again. When you turn round, the boat is already rowing, and your purse is lighter.',{'silver':-2,'xp':5}),
('Step aside, and remember their faces','exp',None,'You step aside. You also count the oars, the patches on the sail and the teeth of the man with the spear. The law speaker is very pleased with you in the morning. Three days later the grain comes home in the same boat, rowed by two men who don\'t want to talk about it.',{'xp':10},None,None)])
road('pasture','Three Sheep Too Many','Two strangers are driving sheep over the hill','pasture',['morning','midday'],'p1_4','Two strangers are driving three sheep over the hill. They are in a hurry. The sheep aren\'t. One of them stops when she sees you, and you know her by the notch in her ear.\n\n"Those are ours," you say.\n\n"Prove it," says the bigger man, and lifts his shield. The other one draws a long knife. The ewe looks from him to you, and goes on chewing.',
'When it is over, the men are far down on the other side of the hill, and one of them has lost a shoe. The three sheep haven\'t moved. They walk home in front of you as if they had planned the whole thing. Your aunt finds a silver clasp in the wool of the biggest one.',[
('Run straight at the shield','do',('STR',12),'You run. He had expected talk. The shield hits him on his own nose, and he rolls a good way down the hill inside it, like a cheese. The man with the knife goes after him to see how it ends. He has dropped two pieces of silver.',{'xp':15,'silver':2},'You run, and the shield is made of oak. You lie on your back for a while and look at a cloud. When you get up, the men are gone. So is one of the sheep, but she comes home by herself in the evening, very pleased with her day.',{'hp':-3,'xp':5}),
('Call the sheep by name','talk',('WIS',12),'"Come, Butter," you say. "Come, Cloud. Come, Trouble." All three of them walk over to you and stand behind your legs. The big man lets his shield sink. "She\'s really called Trouble?" he asks. You tell him to come closer and find out.',{'xp':15},'You call them by the names of the wrong three sheep. They are deeply offended. By the time you have remembered, the men have driven them over the ridge, and you spend the whole day getting them back.',{'hp':-1,'xp':5}),
('Offer them bread to leave the sheep','talk',None,'They haven\'t eaten since yesterday. It turns out that this is the whole story. They sit down in the heather with your bread, and the smaller one cries a little. "We\'d never have known how to cook one," he says.',{'food':-1,'xp':10},None,None)])
json.dump({'pack':'hearth','version':1,'scenes':scenes,'talks':talks,'quests':quests},open(R+'hearth13.json','w'),ensure_ascii=False,indent=1)
json.dump(data,open(R+'tester/animals.json','w'),ensure_ascii=False,separators=(',',':'))
print('animals ok',len(scenes),list(talks))
