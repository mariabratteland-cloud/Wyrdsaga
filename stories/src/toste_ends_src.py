"""How it ends between the hero and Toste (idea J, part 7, 30.12). ChatGPT: slutt7_raw.json (six endings: love or friendship, good, okay or bad). The two ways back to him: here.
Runs after endings_src and adds to hearth12.json. When they come: tendNow() and backNow() in tester/tends.js. Marks, new choices and echoes of slutt7 are read by deeds_src.py"""
import json
R='/mnt/project-files/dnd-spill/design/scenes/'
D=json.load(open(R+'slutt7_raw.json'));H=json.load(open(R+'hearth12.json'));OUT=[]
SKIP={'en_ta_done','good_ta_love','bad_ta_love','good_ta_friend','bad_ta_friend','en_ta_away'}
def fl(f):
    if f.startswith('en_ta_'):return 'ho_tend_'+f[6:]
    return 'ho_'+f.replace('good_','').replace('bad_','')
WARM={'love_good','love_okay'}   # sitting outside with peas, green grass under the pine
CAST={}
for s in D['scenes']:
    k=s['id'][6:];s['id']='ho_tend_'+k;s['rel'],s['state']=k.split('_')
    s['needs']={'flags':[],'not_flags':[],'state':[],'min_age':18,**({'warm':1} if k in WARM else {})}
    for c in s['cast']:CAST[c['id']]=c
    for st in s['steps'].values():
        st['day']=s['time']!=['evening']
        for c in st['choices']:
            c.pop('req',None);c.pop('bad',None)
            if c.get('thread'):c['th']=c.pop('thread')
            else:c.pop('thread',None)
            e=c['win']['effects'];last=c['win'].get('next') is None;e['flags']=[fl(f) for f in e.get('flags',[]) if f not in SKIP]
            if last:
                assert s['id']+'_done' in e['flags'],s['id']
                e['xp']=25;e['people']=[{'id':'toste','bond':{'good':8,'okay':4,'bad':0}[s['state']]}]
                if s['state']=='bad':e['toste']='gone';e.pop('people')
    OUT.append(s)
# ---- the door that stands ajar
T,BG,DR=CAST['toste'],CAST['bergny'],CAST['drifa']
def ch(t,k,mark,th,x,**e):
    e.setdefault('flags',[]);return {'t':t,'k':k,'mark':mark,**({'th':th} if th else {}),'win':{'text':x,'effects':e}}
def sc(i,title,label,at,time,cast,steps,start,pic):
    for st in steps.values():st.setdefault('pic',pic);st['day']=True
    OUT.append({'id':i,'title':title,'label':label,'k':'talk','at':at,'who':'toste','repeat':False,'adult':True,'where':['village'],'season':[],'time':time,'needs':{'flags':[],'not_flags':[],'state':[],'min_age':18},'cast':cast,'start':start,'steps':steps})
FOUND='''"There you are!" shouts the woman on the wool boat, before she has even thrown the rope. She holds up a strip of bark. "He read yours eleven times. I counted. Then he asked if I had room for one more on the way back, and then he said no, and then he asked again."

On the bark it says, in small, neat runes: "I would like that. T." Underneath he has carved a very small bird. It looks more like a turnip.

She takes you along on her next trip. It's two days with your back against a sack of wool. The dyer's house lies by itself beside a stream that runs red one day and yellow the next.'''
OTHER='''You've had wool to deliver to the dyer's house in the east. That's what you tell people, at least. It's two days by boat, and you've got one bag of wool. Your aunt looked at the bag and didn't say anything. She put in an extra loaf.

You haven't told anybody that you were coming. But people travel on that road, and they talk about who has mended what in Alder Bay, and for whom.

The dyer's house lies by itself beside a stream that runs red one day and yellow the next.'''
sc('ho_tback_love',"The Dyer's House",'The boat that takes wool east has room for one more','harbour',['morning','midday'],[T],{
 'boat':{'text':OTHER,'alt':[{'flag':'ho_ta_find_love','text':FOUND}],'choices':[
  ch('Knock on the door like everybody else','do',0,'','''Nobody answers. You knock once more. Then you hear something from behind the house: three notes on a fiddle, and somebody who says "Sorry" to a goat.

You go round the corner. The tune stops in the middle.'''),
  ch('Sit down by the stream, and wait until he comes himself','do',1,'people','''It takes most of the afternoon. You see a curtain move, twice. You eat half the loaf and put the other half on a flat stone, a bit away from you.

In the end the stone creaks. Somebody has sat down on it. "It's good bread," says a low voice. "Your aunt is well, then."'''),
  ch('Call out who you are, so that he can choose to go out of the back door','talk',1,'word','''"It's me!" you shout. "I'm standing here. I'm not coming any closer. If you'd rather not, there's surely a back door."

There's a long silence. "There is one," says a voice you know through the wall. "I'm standing in it." You can hear his boots go one step out, and one step back again. Then the front door opens.''')]},
 'talk':{'text':'''Toste has got blue hands up to the elbows, and there's yellow in his beard. He's thinner. He takes off his cap, looks at the marks that he has put on it, and puts it on again.

"I've practised this," he says. "I practised on the goat. She was much better at it than I am." He looks at you, quickly, and then for longer. "People come by here. They tell me things about you. At first I went out when they did. Then I began to stay in the room."

He moves over on the stone, so that there's space for one more. "I haven't stopped," says Toste. "I want you to know that. I've only been frightened. They're two different things, and I have had plenty of time to look at both."''','choices':[
  ch('Say what you did, all of it, and ask him to come home when he can','talk',2,'word','''You don't leave anything out. It takes a long time, and he doesn't help you. He only listens, with his blue hands quite still in his lap. When you have finished, the stream has turned red.

"You didn't say 'but' one single time," says Toste. "I was listening for it." He gets up. He sits down again. "I'd have to tell the dyer. And the goat." Then he lays his forehead against yours, and both of you become blue.

The latch at home makes a sound again when you come in the door. He loosened it himself, the very first evening. "I like to hear who's coming," he says.''',toste='back',flags=['ho_tback_love_done'],people=[{'id':'toste','bond':15}],xp=30,log='You went east to the dyer\'s house and told Toste everything. He came home with you.'),
  ch('Ask if you can be friends, and leave the rest lying','talk',1,'people','''He thinks about it for so long that a duck has time to swim past. "Yes," says Toste. "I would like that. I've missed your stories more than I've missed my own bed." He swallows. "It'll sting a bit. But so does the blue, and it comes off in the end."

He walks with you to the boat and carries your empty bag. A few weeks later he's sitting in the corner of the hall that has the least light, as if he'd never got up. He has kept a place for you. There's half an onion on it.''',toste='friend',flags=['ho_tback_love_done'],people=[{'id':'toste','bond':8}],xp=25,log='You went east to the dyer\'s house. You and Toste are friends now, and he has come back to the village.'),
  ch('Say that you only came to listen, and go home again alone','do',1,'people','''So he talks. He talks about the latch, and about lying awake, and once he gets angry, and looks quite shocked at himself. You don't answer. You nod. When he's finished, he looks as if he has put down something heavy.

"Thank you," he says. "Nobody has ever done that. Come here all this way, and not wanted anything." He stands on the bank until the boat has gone round the bend. Then he runs. You can see his cap above the reeds for quite a long way. "ONE MORE TIME!" he shouts. "COME ONE MORE TIME!"''',people=[{'id':'toste','bond':6}],xp=15,log='You went east to the dyer\'s house and listened to Toste. He asked you to come again.')]}},'boat','p4_1')
MARKET='''The market across the bay smells of smoke, sheep and wet wool. The six heifers were seasick the whole way, and so was the woman who owns them. You've got half a stick with a mark on it, and a flute with one note missing.

There's a long shed where the players eat. You can hear it before you can see it. In the middle of all the noise there's a fiddle, and it's playing the boat song from the feast.'''
COMES='''There's a man sitting on an upturned boat down at the landing, with his back to the village. He has a cap that you know. He gets up when he sees you, and then he bows, since he can't think of anything better.

"I was only going past," says Toste. It's a very long way to go past. "People talk on the road, you see. Everywhere I came they were talking about somebody who had mended something in Alder Bay. I thought that I'd like to meet that one."

He has got a fiddle with him, but no pack. The pack is standing a good bit further away, as if it hadn't made up its mind.'''
sc('ho_tback_friend','I Could Manage Supper','Somebody at the landing is asking for you','harbour',['morning','midday'],[T],{
 'shed':{'text':COMES,'alt':[{'flag':'ho_ta_find_friend','text':MARKET}],'choices':[
  ch('Sing the last word of the song, much too late','do',1,'people','''"...ASHORE!" you sing, long after everybody else would have finished. The fiddle howls. Then there is a sound that starts low down and ends in a high squeak.

"I took that note out on purpose," says Toste, and wipes his eyes. "I thought that if you found it, you would come. And if you didn't find it, you would come and complain."'''),
  ch('Give him some food before you say anything at all','do',1,'people','''You buy a smoked fish from a man who is passing, and cut it in two. You're careful about it. You lay one half against the other, and cut a little sliver off the one that is too big. You eat that one yourself.

Toste looks at the two halves. He looks for longer than it takes to see that they're the same. "Yes," he says to himself. "Yes. That's fish."'''),
  ch('Ask him if he has counted his knives','talk',0,'','''It comes out before you've thought about it. Toste stops. He looks down at his belt. One, two, three. "I have now," he says.

Then he begins to laugh, and he laughs so much that he has to hold on to you. "Nobody else would dare to say that," he gets out. "I had forgotten how terrible you are."''')]},
 'supper':{'text':'''You find a bench with your backs to a wall. Toste turns his bowl round three times before he begins to eat. "I had thought that I'd be angry," he says. "I had a whole speech. It rhymed in several places."

He pokes at an onion. "But I sat there in the evenings, and somebody would tell a good story, and I turned round to see if you were laughing. And there was a stranger sitting there. He was very nice. He didn't laugh at all in the right places."''','choices':[
  ch('Ask him to come home to the village, and promise him nothing that you can\'t keep','talk',2,'word','''"I can't promise that I'll never do anything stupid," you say. "I can promise to tell you first, before you hear it from somebody else." Toste holds out his hand. You shake it. There's onion on it.

"That's a much better promise than the ones I had written for you," he says. He goes and fetches his pack, and has a little talk with it on the way.

Drifa is standing on the pier when the two of you come ashore together. She doesn't change her face. She only unties a key from the drum cord, and throws it. It's you she throws it to.''',toste='friend',flags=['ho_tback_friend_done'],people=[{'id':'toste','bond':14},{'id':'drifa','bond':4}],xp=30,log='You had supper with Toste, and he came home to the village. Drifa threw you the other key.'),
  ch('Tell him that you have missed him, and leave the rest to him','talk',1,'people','''He puts down his spoon. "Say it again," says Toste. "I wasn't quite ready." You say it again. He nods, with his mouth shut tight, and looks at the wall for a while.

"I've got a stool in the hall," he says then. "In your village. I was afraid that somebody else had taken it." Nobody has. They've been walking round it the whole time, and Yusuf has dusted it every Saturday. When Toste sits down on it again, it creaks, and the whole hall says "Ah".''',toste='friend',flags=['ho_tback_friend_done'],people=[{'id':'toste','bond':12}],xp=25,log='You told Toste that you had missed him. He has taken back his stool in the hall.'),
  ch('Eat your supper and say goodbye, until next time','do',0,'','''You talk about herring, and about a man in the south who has taught a goose to open doors. It's a good evening. Nobody asks anybody for anything.

"Same time some other day?" says Toste when the bowls are empty. "I could manage another one." He walks off along the beach. This time he's playing while he walks, so you can hear for a long time where he is.''',people=[{'id':'toste','bond':5}],xp=10,log='You had supper with Toste, and the two of you agreed to do it again.')]}},'shed','p4_3')
for s in OUT[-2:]:
    a,b=list(s['steps'])
    for c in s['steps'][a]['choices']:c['win']['next']=b
H['scenes']+=OUT
# ---- what they say afterwards. Always last in the list, so that old saves keep their numbers. tl = also for a husband
G={'toste':[
 ('ho_tend_love_good_done',['ta_goodbye'],'Toste has peas in his pockets. He has had them there for days. "I keep one in each," he says. "When somebody asks me how it went with us, I give them one, and tell them to plant it and wait." He looks down. "I\'m afraid that there may be quite a lot of peas in this village next year."'),
 ('ho_ta_spring_walk',['ta_goodbye'],'"I\'ve cut a new mark in the bark," says Toste. "For the spring. It has got a small person in it who is lying in the mud." He shows you. It\'s a very good likeness. "There are two walks left," he says. "I can wait. I only wanted to mention that the grave has a seat."'),
 ('ho_tend_love_okay_done',['ta_goodbye'],'"I told somebody yesterday that you\'d be coming," says Toste. "And then I had to sit down, since I noticed that I believed it." He smiles into his beard. "It\'s much less work than thinking of a reason."'),
 ('ho_tend_friend_good_done',['ta_goodbye'],'"I have seen a whole play now," says Toste. "From the front. I tell everybody I meet." He lowers his voice. "I went back the next evening, to see if it was as good from behind. It was. But there was nobody beside me who squeaked."'),
 ('ho_tend_friend_okay_done',['ta_goodbye'],'Toste opens and shuts a small shutter for you. A wooden gull looks out, and goes in again. "Nobody has ordered it," he says. "Nobody has paid for it. I made it because I wanted to." He looks quite proud. "I did ask myself first. Politely. And I said yes."'),
 ('ho_tback_love_done',['ta_goodbye','ta_m_friendnow'],'Toste still has a little blue under his fingernails. "It won\'t come out," he says. "I\'ve tried everything." He looks at them, and then at you. "I think that I\'ll keep it. Then I can see how far I went, and that there was a way back."'),
 ('ho_tback_friend_done',['ta_goodbye'],'"I counted my knives this morning," says Toste. You wait. "Three," he says. "And then I thought: why am I standing here counting? I\'ve got a friend to have breakfast with." He puts half an onion in your hand.')],
'bergny':[('ho_ta_gone',[],'Your aunt has put out one bowl too many again. She stands there with it, and then she fills it anyway and puts it by the door. "For the cat," says Bergny. You haven\'t got a cat that eats onions. "News travels along that road," she says. "Make sure that it\'s good news."')]}
for p,L in G.items():
    for f,no,t in L:H['extra_greet'].setdefault(p,[]).append({'text':t,'needs':{'flags':[f],'tl':1,**({'not_flags':no} if no else {})}})
json.dump(H,open(R+'hearth12.json','w'),ensure_ascii=False,indent=1)
# the travelling singer asks about somebody that the hero sent away. It is something else when he went himself
d=json.load(open(R+'hearth9.json'));n=0
for s in d['scenes']:
    if s['id']=='ho_e_trader' and 'ho_ta_gone' not in s['needs']['not_flags']:s['needs']['not_flags'].append('ho_ta_gone');n+=1
json.dump(d,open(R+'hearth9.json','w'),ensure_ascii=False,indent=1)
print(len(OUT),'scenes for Toste')
