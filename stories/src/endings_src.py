"""The three endings of A Hearth of Your Own (idea J, 30.12). ChatGPT: slutt2_raw.json (three feasts on Winter Nights, small signs). What comes of the feasts: here.
Runs after deeds_src. Writes hearth12.json (scenes, greetings) and tester/signs.json. Engine: tester/endings.js"""
import json
R='/mnt/project-files/dnd-spill/design/scenes/'
D=json.load(open(R+'slutt2_raw.json'))
FIX=[('"By somebody who can get out of it again','"Somebody who can get out of it again')]
def fl(f):return 'ho_'+f if f.startswith(('good_','bad_','en_')) else f
def fx(t):
    for a,b in FIX:t=t.replace(a,b)
    return t
OUT=[];hit=set()
for s in D['scenes']:
    s=json.loads(fx(json.dumps(s,ensure_ascii=False)).replace(FIX[0][0].replace('"','\\"'),FIX[0][1].replace('"','\\"')))
    s['needs']['flags']=[fl(f) for f in s['needs']['flags']];s['needs']['not_flags']=[];s['needs'].pop('season');s['needs'].pop('day')   # when: feastNow() in endings.js
    s['if']=s.get('if',[])
    for st in s['steps'].values():
        for c in st['choices']:
            c.pop('req',None)
            if c.get('thread'):c['th']=c.pop('thread')
            e=c['win']['effects']
            if 'flags' in e:e['flags']=[fl(f) for f in e['flags']]
            if c['win'].get('next') is None:e['xp']=30
    OUT.append(s)
assert 'Somebody who can get out' in json.dumps(OUT),'fix did not hit'
# ---- part 3 (slutt3_raw.json): nine things that only happen when it stands like that with the hero. When: growNow() in endings.js
WARM3={'en_sand_eyes','en_dog_trial','en_seed_floor','en_last_crossing'}   # not in winter
for s in json.load(open(R+'slutt3_raw.json'))['scenes']:
    n=s['needs'];n['flags']=[fl(f) for f in n['flags']];n['not_flags']=[fl(f) for f in n['not_flags']]
    if s['id'] in WARM3:n['warm']=1
    for st in s['steps'].values():
        for c in st['choices']:
            c.pop('req',None)
            if not c.get('roll'):c.pop('roll',None)
            if c.get('thread'):c['th']=c.pop('thread')
            for w in('win','lose'):
                e=(c.get(w) or {}).get('effects',{});e.pop('renown',None)
                for k in('flags','drop'):
                    if k in e:e[k]=[fl(f) for f in e[k]]
    OUT.append(s)
# ---- what comes of it some days later: id, flag, after which feast, days, place, who, time, title, label, text, answers
DAY=['morning','midday'];EVE=['evening']
F=[
('amends','good_hearth_make_amends','bad',1,'hall','hroar',DAY,'A Dozen Faces','Go into the hall and ask what you can put right',
'''Bergny walks with you as far as the door of the hall. "I'll be out here," she says. "If they throw you out, try to land on your feet."

Inside a dozen people stop eating. You say that you have come to ask what you can put right. Nobody answers. You can hear somebody's spoon sliding slowly down into their soup.

Then Hroar pushes out the bench on the other side of his table with one foot. "My back wall," says the smith. "It fell down in the autumn rain. I stood in it alone for two days, and I thought about you the whole time. It wasn't kindly."''',[
 ('Take off your cloak and go to the wall with him now','do',2,'home','''You carry stone until you can't feel your fingers. Hroar doesn't say much. Around midday he says "Left a bit", and later he says "No, MY left".

When it gets dark, the wall stands. He leans on it with his whole weight. Then he makes you do the same. "I'll tell them," he says. "They'll want to come and push it." They do. There is a line, and your aunt is first in it.''',dict(hroar=14,ubbe=4,hp=-1,log='You went to the hall to make amends, and built up the smith\'s wall with your own hands.')),
 ('Ask the others what you owe them, too','talk',2,'word','''It takes the whole morning. One wants an apology. One wants a spade back. A woman by the fire only wants you to know that she waited for you all one evening, with a light in the window. You don't explain anything. You say it back to each of them, so that they can hear that you have understood.

Hroar counts on his fingers. "That's eleven," he says. "And my wall." When you come out, Bergny is blue with cold. "Eleven?" she says. "That's not so bad. I had guessed twenty."''',dict(hroar=8,yusuf=5,bergny=6,log='You stood in the hall and let everybody say what you owed them. There were eleven of them, and a wall.')),
 ('Offer him one day of work for one fallen wall','talk',0,'','''"One day," says Hroar. He thinks about it. "That's fair. It isn't friendly, but it's fair." You shake hands on it over the soup.

You work side by side until evening, and at sunset he puts down his hammer in the middle of a stone. "That was the day," he says. The wall reaches up to his knees. He looks at it, and then at you. "You could ask me what I'm doing tomorrow," he says.''',dict(hroar=6,log='You worked off one day at the smith\'s fallen wall.'))]),
('road','en_hearth_roadwork','bad',5,'home','grelod',DAY,'The Road Below the Farm','Go on mending the road below the farm',
'''You have been digging for five days. People have passed you with their eyes on their own shoes. Nobody has said much, but nobody has sunk in up to the knees, either.

This morning a cart has stopped below the gate. It's Grelod's, and it's full of cabbages. She is standing beside it with her arms folded, looking at the hole that you filled in yesterday.

"I've driven round that hole for eleven years," she says. "I know exactly how far to lean. Today I leaned, and there was no hole." She nods at the ditch. There are cabbages in it.''',[
 ('Climb down and pick up every one of them','do',1,'people','''There are forty-one. You wipe the mud off them with your sleeve and hand them up, and Grelod inspects each of them as if you might have done something to it. Bergny has come down with the narrow shovel. She sits down on the wall to watch.

"There's another hole by the bridge," says Grelod when the cart is full. She holds out her hand and pulls you up from the ditch. "I'll bring gravel. And I shall drive very slowly past there and tell people who did this one."''',dict(grelod=12,log='You mended the road below the farm, and picked forty-one cabbages out of the ditch.')),
 ('Ask her to show you the other holes that she knows','talk',2,'home','''Nobody knows the holes in Alder Bay as Grelod does. She takes you along the whole road, and introduces you to them. One is called the Soup Bowl. One is called Torgrim's Other Boot, and that's a sad story.

You mark each of them with a stick. When you turn round, two neighbours are walking behind you, each with a spade. "She said that there was a list," says one of them. "I've got one that isn't on it."''',dict(grelod=9,torgrim=4,log='Grelod showed you every hole in the road, and two neighbours came with spades.')),
 ('Laugh. You have earned that much','talk',0,'','''You can't help it. You have to lean on the spade. Grelod watches you with a face like a shut door, and then the corner of her mouth moves. It's a very small movement. You are probably the only one in the village who has seen it.

"Finished?" she says. "Good. You take the ditch, and I'll hold the horse." The horse doesn't need holding. It's eating a cabbage.''',dict(grelod=5,log='You filled a hole that Grelod had driven round for eleven years.'))]),
('closed','bad_hearth_closed','bad',6,'home','bergny',EVE,'The Bar Across the Door','Sit down by the fire. It has been a quiet week',
'''The bar has been across the door for six evenings. It's as peaceful as you said that it would be. The fire crackles. The goat chews. On the far side of the hearth Bergny is eating soup with her back half turned.

She has started to talk to the pot. "It could do with more salt," she tells it. "I'd ask somebody, but we don't have visitors."

Then you hear steps outside. They come right up to the door and stop there. Somebody breathes. You both sit quite still. After a while the steps go away again, slowly, down towards the gate.''',[
 ('Lift the bar and run after them','do',2,'people','''You run out in your socks. There is snow on the path, and halfway down to the gate you catch up with Ubbe. He has a chair under each arm.

"I was only going to give them back," he says. "Then I saw that it was shut, and I thought..." He doesn't get any further, because you've taken one of the chairs and are carrying it up to the house. "Have you eaten?" you ask.

Your aunt has already moved her stool. It stands beside yours, and there is a third bowl on the hearth. She has put salt in the soup.''',dict(ubbe=10,bergny=12,log='You lifted the bar from the door again and ran after Ubbe in your socks.')),
 ('Take your own stool and move it over to Bergny','do',1,'home','''You put it down beside hers. She doesn't look at you. She looks at the stool, and then she moves her feet, so that there is room for yours in the warm place.

"It's not the soup I miss," she says after a long time. You know that. You get up and lift the bar down, and lean it in the corner behind the brooms. Nobody comes that evening. But when a log cracks, your aunt lifts her head, and she doesn't look sorry that she did.''',dict(bergny=10,log='You moved your stool over to Bergny, and took the bar down from the door.')),
 ('Say that it was probably only the wind','talk',-1,'word','''"The wind," says Bergny. "It has got big feet, then."

She gets up and rinses her bowl. In the morning there are two chairs standing outside the gate, with snow on the seats, and beside them there is a long line of footprints that turns round. Your aunt carries the chairs in one at a time. She doesn't ask you to help her.''',dict(bergny=-4))]),
('listen','good_hearth_listen','okay',1,'well','njal',DAY,'A Nudge from Njal','Meet Njal by the well, and hear what the others have to say',
'''Njal is waiting by the well in his thickest socks. He has brought the woman who always sings the verse about the grain chest. She doesn't look as if she had come of her own free will. He has probably promised her a fish.

"Go on," says Njal. "I'll do the kicking."

She takes a deep breath. "Some days you're the best neighbour we have," she says. "You carried my wood for a whole week. Then you walk right past me, as if I was a post. I never know which one of you is coming up the road."

You feel it all the way out in your fingers how much you want to explain.''',[
 ('Keep your mouth shut until she has finished','do',2,'people','''There is more. There is a pail that you borrowed, and a joke that you made in the hall. You open your mouth once, and something soft hits you on the shin. "That was the wind," says Njal.

When she has got to the end, she looks quite surprised. "I've never been allowed to finish before," she says. "Not even at home." You ask how the verse goes, the one about the chest. She sings it for you. The seal had gone in there for a bit of peace and quiet.''',dict(njal=10,xp=10,log='You listened to a neighbour until she had finished. Njal only had to nudge you once.')),
 ('Say that both of them are you, and that you are sorry','talk',1,'word','''"Both of them are me," you say. "I'm sorry about the one who walks past. I'm usually only thinking about something, and it's hardly ever anything important."

She laughs before she can stop herself. "What were you thinking about on market day?" You try to remember. It was cheese. "CHEESE," she says to Njal. "And I've been angry since the first snow." She picks up her bucket. "Next time I'll throw something at you."''',dict(njal=7,log='You said that you were sorry, and had to admit that it was mostly cheese.')),
 ('Tell her about all the times when you were tired','talk',-1,'people','''Njal nudges you. You go on. He nudges you again, and that isn't a nudge any more. You have a great deal to say about how early you get up, and how far it is to the harbour.

When you have finished, the bucket is full and the woman is gone. "She went at the part about your back," says Njal. He rubs his toes. "I ought to have worn boots."''',dict(njal=-3))]),
('small','en_hearth_small_feast','okay',28,'home','oddveig',EVE,'Without a Fish','You have promised supper to Njal and Oddveig tonight',
'''It's the first evening of the month. You have cooked, swept and put out four bowls. Up the path come Oddveig and Njal, and Njal is holding his empty hands up in the air, so that everybody can see them.

"I didn't recognise him," says Oddveig. "I nearly hit him."

Behind the two of them, at the gate, stands a third one. It's a neighbour who stayed at home on Winter Nights. He is turning his hat round and round. "I told him that he could walk with me as far as the gate," says Oddveig loudly. "I never said anything about what happens AFTER the gate."''',[
 ('Go down and ask him in yourself','do',1,'people','''You meet him halfway. He says that he has already eaten. You say that that's a pity, because there is too much. He says that he could possibly eat a little more.

He eats three bowls. Afterwards he sings the seal song from beginning to end, with all the verses, and barks as well. "And that," says Bergny to the pot, "makes five." She says it several times that evening. She seems to like the sound of it.''',dict(oddveig=8,njal=6,bergny=6,log='You kept your promise about a small supper, and a neighbour who had stayed away came, too.')),
 ('Set a fifth bowl on the table and leave the door open','do',1,'home','''You don't say anything. You put the bowl on the end of the table that can be seen from the gate, and let the steam do the rest. It takes some time. The soup has to be warmed up twice.

Then there's a cold draught, and a hat on the bench. "It was open," says the neighbour. "It was," says your aunt. Njal takes a small dried herring out of his sleeve and lays it beside the fifth bowl. "I feel naked without one," he says.''',dict(njal=9,bergny=5,log='You kept your promise about a small supper, and left the door open for one more.')),
 ('Shut the door. You only cooked for four','do',-1,'people','''It's true, too. There are four portions. It's a good supper, and Oddveig wins at dice. But she has put herself where she can see out through the hatch, and from time to time she tells you what is going on.

"He is still there," she says. "Now he has sat down on the wall. Now he has got up again." A little later she says, "Now he's gone," and takes the last of the bread.''',dict(oddveig=-3,njal=2,log='You kept your promise about a small supper for Njal and Oddveig.'))]),
('open','good_hearth_open_supper','good',7,'home','bergny',EVE,'Every Seventh Evening','Cook supper for everybody who usually eats alone',
'''It's the seventh evening. You had thought that there would be four or five of them. There are nineteen. They stand in line in the yard, each with a bowl and a spoon, and hardly any of them know what to say to each other.

You have put in the barley. All of it. It has begun to grow. It has lifted the lid, and is on its way down the side of the pot.

"I said early," says Bergny. She has pulled up a chair, and has both feet on a stool. "I wanted to be sure of a good seat." She points with her spoon. "It's coming out on the left."''',[
 ('Call everybody in to help you before it reaches the floor','talk',1,'people','''Nineteen people with nineteen spoons turn out to be exactly enough. They stand round the pot and eat as fast as it grows. It's a close thing. Somebody shouts "LEFT!", somebody else shouts "It's got the ladle!", and an old man who hasn't spoken to anybody since the summer laughs until he has to be held up.

When it is over, they know each other. "Same time next week?" asks the one with the ladle. "Bring a bigger pot," says your aunt.''',dict(bergny=10,xp=10,log='You cooked for everybody who usually eats alone. The barley nearly won.')),
 ('Fill a bowl for Bergny first, and let the barley do as it likes','do',1,'home','''You bring it to her while it's still hot. She takes a spoonful, and chews. She goes on chewing. "Well," says Bergny. "One can also build a wall with it."

She eats all of it. By then somebody has got the lid back on, and somebody else is sitting on the lid. He stays there the whole evening. He says that it's the warmest seat he has ever had.''',dict(bergny=14,log='You cooked for everybody who usually eats alone, and Bergny ate first.')),
 ('Tip in all the salt, and hope for the best','do',0,'','''It stops growing. You will never know why. It lies there in the pot, quite still, as if you had hurt its feelings.

"It tastes of the sea," says the first one in line, in a friendly voice. "I like the sea," says the second one. By the time the line has reached the wall, they have all told each other where they went by boat when they were young. Nobody goes home before midnight. The well has to be visited many times.''',dict(bergny=6,log='You cooked for everybody who usually eats alone. It tasted of the sea.'))]),
]
P={};PL={}
for f in['hearth.json','hearth2.json','hearth6.json']:
    d=json.load(open(R+f))
    if 'town' in d:PL=dict((p[0],p[2]) for p in d['town']['places'])
    for i,t in(d.get('talks') or d.get('town',{}).get('talks') or {}).items():P[i]=t['p']
import re
for i,flag,st,days,at,who,time,title,label,text,ans in F:
    ch=[]
    for t,k,mark,th,x,ef in ans:
        ef=dict(ef);E={a:ef.pop(a) for a in('hp','xp','log') if a in ef};E.setdefault('xp',15);E['people']=[{'id':p,'bond':n} for p,n in ef.items()];E['flags']=['ho_d_en_'+i+'_done']
        assert all(p in P for p in ef)
        c={'t':t,'k':k,'mark':mark,'win':{'text':x,'effects':E}}
        if th:c['th']=th
        ch.append(c)
    al=text+''.join(a[4] for a in ans);cast=[who]+[p for a in ans for p in a[5] if p in P]+[p for p in P if re.search(r'\b'+P[p]['name'].split()[0]+r'\b',al)]
    OUT.append({'id':'ho_d_en_'+i,'title':title,'label':label,'k':'talk','at':at,'who':who,'time':time,'repeat':False,'adult':False,'where':['village'],'season':[],'needs':{'flags':[fl(flag)],'not_flags':['ho_d_en_'+i+'_done'],'state':[],'min_age':18,'after':{'en_hearth_'+st:days}},'cast':[P[c] for c in dict.fromkeys(cast)],'start':'a','steps':{'a':{'text':text,'pic':PL[at],'day':time is DAY and at!='hall','choices':ch,**({'fx':'fire'} if at=='home' and time is EVE else {})}}})
# ---- what they say afterwards about the small things that happened that evening
G={'bergny':[
 ('ho_bad_hearth_supper','"I had cold soup on Winter Nights," says Bergny. "I\'m not saying that because of anything. I\'m only telling you what I had." She puts a hot bowl in your hands before you have found an answer.'),
 ('ho_bad_hearth_road','Bergny is standing at the gate, looking down at the lower road. "Dry as a bone," she says. "It was dry on Winter Nights as well. If people don\'t want to come, you can just say so to me. I\'ve buried a husband. I can stand to hear about mud."'),
 ('ho_bad_hearth_cart','"I burned the good birch that night," says Bergny. "So that they would be warm when they came. The ones with the cart." She stacks the new wood very neatly. "Next time you want to be kind to me," she says, "do it with something that is true."'),
 ('ho_en_hearth_walk','"You walked me all the way to the well," says Bergny suddenly, in the middle of the washing up. "On Winter Nights. And then you went home alone." She dries the same bowl twice. "I had the whole hall around me, and I sat there thinking about your socks. They were wet."'),
 ('ho_en_hearth_fear','"I looked at the door the whole evening," says Bergny. "On Winter Nights. I thought that perhaps you would dare after all." She gives you a push with her elbow. "Next time we go in together. I\'ll go first. I\'m broader."'),
 ('ho_bad_hearth_excuse','"Has anybody come over the ridge yet?" asks Bergny. "Those guests of yours, from Winter Nights. They must be very hungry by now." She laughs, but only a little, and then she cuts you the thick end of the loaf.'),
 ('ho_en_hearth_breakfast','"That was a good breakfast," says Bergny. She has said that every single morning since Winter Nights. "Just the two of us, and hot porridge. I had forgotten what my own chair feels like." She leans back and closes her eyes, to show you.'),
 ('ho_en_hearth_carving','Bergny shows you a pat of butter. There are six petals on it, and one of them looks like an ear. "That\'s yours," she says. "I use it on all the butter now. People think that it\'s supposed to be a pig."')],
'ubbe':[
 ('ho_bad_hearth_chair_hire','Ubbe puts both hands in his pockets when he sees you. "They asked me what the chairs cost," he says. "On Winter Nights. I said that you lent them for nothing." He goes red. "I\'m not good at lying. I think that they could see it."'),
 ('ho_en_hearth_lent','"I put the chairs back in the right order," says Ubbe. "There were marks on the floor, so I could see it. The one that wobbles goes by the wall." He clears his throat. "I sat on that one myself in the hall. I thought that I\'d rather, since it was yours."')],
'hroar':[('ho_en_hearth_workdays','"First working day of the month," says Hroar. He has got two spades over his shoulder, and looks like a man on his way to his own hanging. "She wants the ditch deeper. She has always wanted the ditch deeper. When we\'re old, you and I, we\'ll come out on the other side of the world."')]}
def g(p,f,t):G.setdefault(p,[]).append(('ho_'+f,t))
g('ubbe','good_pot_hook','"Seven," says Ubbe. "I\'ve sold seven hooks, with seven hands on them." He holds up his own hand beside one of the marks. "Father wants one, too. He says that it\'s for the soup. But he has hung it on the wall, where people can see it."')
g('ubbe','bad_pot_hook','"Somebody came for one of Father\'s hooks today," says Ubbe. "So I fetched Father. He showed them how it works, and hit himself on the chin." He tries to laugh. "I ought to have said something that time. Well. So ought you."')
g('njal','good_sand_eyes','"There were eleven of them out there this morning," says Njal. "With forks. The one from the last house caught her own supper and mine." He holds up a flatfish. "She said that I looked thin. ME." He has never looked so pleased.')
g('njal','bad_sand_eyes','Njal has his fork over his shoulder, although there is nothing to use it for. "I go out there anyway," he says. "I like to stand and look at the sand. Yesterday I thought that I saw an eye." He scratches his beard. "It was a pebble."')
g('oddveig','good_supper_call','"You were late with the whistle yesterday," says Oddveig. "I had been standing behind your fence since midday." She pokes you with her stick. "I\'ve told two others about it. They\'re practising how to get a leg up."')
g('ylva','good_oak_split','"I sold two oars today," says Ylva. "I told both of them to stand on the blade first. One of them fell off." She grins. "He bought it. He said that he had never met anybody who WANTED him to find the crack."')
g('ylva','bad_oak_split','Ylva looks up from her work. "I turned over an old boat today, and thought that I would ask you what you could see," she says. "And then I thought about it again, and asked Leif." She runs her thumb along the wood. "He said that he didn\'t know. That was what I needed."')
g('alva','good_guest_words','"Somebody asked me today if I knew the one who gets carried to the well," says Alva. "I said yes, in three languages." She balances nine cups past you, and says something over her shoulder that you don\'t understand. The sailors stand up and bow to you.')
g('alva','bad_guest_words','Alva puts your cup down. "Here you are," she says. That is all. Usually you get a story with it. Behind the kitchen door you hear somebody practise a foreign word, quietly, and stop as soon as the floor creaks.')
g('rurik','good_dog_trial','The dog is lying across Rurik\'s feet. "She has started to work when I look, too," he says. "Only a little. She checks first, to see that I haven\'t got a stick." He lowers his voice. "I haven\'t got one. I burned both of them. I\'m limping, but it was worth it."')
g('rurik','bad_dog_trial','"She sleeps outside my door now," says Rurik. "Not inside. She lifts her head when somebody laughs down in the village." He breaks a piece of cheese in two, and lays the big half on the step. "It takes time," he says. "I know how she feels."')
g('grelod','good_seed_floor','"It has come up," says Grelod. "All of it. Not one bare patch." She sounds almost disappointed, since she had brought her worst face with her. Then she gives you a bag of peas. "Your floor squeaks," she says. "I danced on it again to make sure."')
g('grelod','bad_seed_floor','Grelod points out over her field. In the middle of the green there is a brown strip, as broad as a barn door. "I walk round it every morning," she says. "I tell it good morning. I tell it who it\'s from, as well."')
g('yusuf','good_last_crossing','"She has had word from her son," says Yusuf. "The shoes fit. He has already lost one of them in the sea." He puts a bowl in front of you, and it\'s fuller than usual. "Thirty-two sacks. I tell everybody who asks if they can trust you. I count them on the table with beans."')
g('yusuf','bad_last_crossing','Yusuf counts your silver twice. Then he counts it once more. "Forgive me," he says. "It isn\'t you." He looks over at the boatman, who is eating by himself in the corner. "Well," says Yusuf. "It is, a little."')
g('thorolf','good_first_word','"I was at your neighbour\'s yesterday," says Thorolf. "He told me a story. It took until evening, and I didn\'t fall asleep once." He leans on his staff. "It was about a cow. I\'ve never heard a better one. You are in it, right at the end. You\'re the one who brings the water."')
g('thorolf','bad_first_word','"I\'ve been thinking about that hayfield," says Thorolf. He shuts his eyes. You believe that he has fallen asleep, and are about to go. "He has stopped coming to the thing," he says, with his eyes still shut. "It has become very quick now. I don\'t like it."')
GR={p:[{'text':t,'needs':{'flags':[f]}} for f,t in L] for p,L in G.items()}
# ---- what people say about how it is going (slutt6): three each, for 24 people. Always last, so that old saves keep their numbers
HOWWARM={('grelod','okay'),('hallgerd','good'),('groa','okay')}   # digging, roots, wading: not in winter
for x in json.load(open(R+'slutt6_raw.json'))['says']:
    n={'how':x['state']}
    if (x['who'],x['state']) in HOWWARM:n['warm']=1
    if x['who']=='leif' and x['state']!='okay':n['flags']=['ho_leif_home']   # he talks about living with the hero
    GR.setdefault(x['who'],[]).append({'text':x['text'],'needs':n})
json.dump({'pack':'hearth12','scenes':OUT,'extra_greet':GR},open(R+'hearth12.json','w'),ensure_ascii=False,indent=1)
# ---- the signs: where and when each of them can be noticed. home = in the morning at home, * = on the way, anywhere in the village
AT=['home','*','home','*','well','harbour','home','harbour', 'well','hall','harbour','home','*','*','home','*', 'home','well','harbour','*','home','hall','pasture','home']
WARM={4,12,13,19,22}     # dust, drawing in the dirt, digging, still leaves, hay: not in winter
S=[{'s':x['state'],'t':x['text'],'at':AT[i],**({'warm':1} if i in WARM else {})} for i,x in enumerate(D['signs'])]
assert len(S)==len(AT)==24
json.dump(S,open(R+'tester/signs.json','w'),ensure_ascii=False)
print(len(OUT),'scenes',len(S),'signs')
