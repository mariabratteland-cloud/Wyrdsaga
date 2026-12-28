"""The hero's own pregnancy (or becoming a father), told for each of the 15 folk.
dialog1_raw.json (ChatGPT) + the corrections below -> tester/pregfolk.json, used by tester/pregfolk.js"""
import json,re
F=json.load(open('dialog1_raw.json'))['folk']
KEYS=['carry_sign','carry_dream','carry_belly','carry_kick','carry_birth','father_dream','father_birth','child_first']
# folk, key, number, old, new
FIX=[
('hum','carry_sign',1,'This morning you find your aunt there with a bowl.\n\n"I wondered when you\'d come. Shall we work out when you last bled?"','This morning you find your aunt there with a bowl.\n\n"I thought that we had mice," says Bergny. She looks at you for rather a long time. Then she fills the bowl.'),
('hum','carry_birth',0,'until you can\'t quite say it.','until you have no breath left to say it with.'),
('hum','father_birth',0,'"I thought you\'d have a taste when I wasn\'t looking," she says, and empties it.','"I have been hungry since midnight," she says, and empties it.'),
('hum','father_dream',0,'takes your thumb and guides you through the first rune','takes hold of your thumb and shows you how to cut the first rune'),
('dwarf','carry_belly',0,'"I was going to ask how far along you were. I see we\'re a hand\'s width past the anvil."','"I was going to ask how far along you were," he says. "Now I can measure it."'),
('dwarf','carry_kick',1,'You move your fingers apart in alarm until you work out that you\'re measuring a bottom.','The foot suddenly feels as broad as a loaf. It takes you a moment to understand that you are measuring a bottom.'),
('delf','carry_birth',0,'One keeps hold of your wrist so the others can find you.','One of them keeps hold of your wrist, so that they do not lose you in the dark.'),
('delf','child_first',1,'There is a corner where you used to sit unseen and listen to Bergny talk to herself.','There is a corner where you used to sit unseen as a child, and listen to Bergny talk to herself.'),
('jot','carry_belly',1,'"I know better than to offer you an empty one."','"One on each shoulder," she says. "Then you will walk straight."'),
('valk','father_birth',1,'"You came quickly," says {o}. "Who gave the word?"','"You came quickly," says {o}. "Nobody had even called you yet."'),
('valk','carry_belly',1,'"You put your hand there just before you step to the left."','"You put your hand there every time, just before you step to the left," says the fighter.'),
('wolf','carry_sign',1,'You go looking for the sausage.','You go looking for the sausage. You are hungry all the time now.'),
('chg','carry_belly',0,'"A few more months,"','"Two more months,"'),
('hk','carry_kick',1,'You know what a single tap means when the hill folk trade. You knock twice on the ground to refuse.','When the hill folk trade, one knock means yes, and two knocks mean no. You hurry to knock twice on the ground.'),
('hk','father_dream',0,'The seller wants your finest silver buckle for a place to sleep.','The seller wants your finest silver buckle for it.'),
('god','child_first',1,'Bergny hangs up the first sheet and steps under it with you.','Bergny hangs up the first blanket, and then the three of you stand there and watch it dry.'),
('god','carry_sign',1,'the wool has twisted itself into a little blanket with a raven woven into each corner.','the wool has twisted itself into a little cap with a raven on it. It would only fit somebody very small.'),
('sea','father_birth',0,'the boat carrying the last of the village women will have trouble landing','the boat with the last of the women who are coming to help will have trouble landing'),
('trl','carry_sign',0,'"Your troll aunt likes the bark best," she says.','"Your Aunt Gyda likes the bark best," she says.'),
]
for f,k,i,a,b in FIX:
    assert a in F[f][k][i],(f,k,i,a);F[f][k][i]=F[f][k][i].replace(a,b)
# the hero's aunt on the troll side is called Gyda, and is only there when the hero has met her
GYDA='ho_f2_trl_done'
# things that grow, bloom or buzz do not happen in winter
NOWINTER={('hum','carry_sign',0),('lelf','carry_belly',1),('hul','carry_sign',1),('hul','carry_kick',0),('hid','carry_belly',1),('hid','child_first',1),('wolf','carry_kick',0),('wolf','child_first',1),('god','child_first',0)}
# only fits the very first kick
FIRST=re.compile('first (?:kick|time)')
out={}
for f,d in F.items():
    out[f]={}
    for k in KEYS:
        L=[]
        assert len(d[k])==2
        for i,t in enumerate(d[k]):
            e={'t':t.strip()}
            if 'troll aunt' in t.lower() or 'Aunt Gyda' in t:
                e['t']=e['t'].replace('Your troll aunt','Your Aunt Gyda').replace('your troll aunt','your Aunt Gyda');e['flag']=GYDA
            if (f,k,i) in NOWINTER:e['nowinter']=1
            if k=='carry_kick' and FIRST.search(t):e['first']=1
            assert not re.search(r'\{(?!o\}|child\})',t),t
            assert ('{child}' in t)==(k=='child_first'),t
            assert ('{o}' in t)<=k.startswith('father'),t
            L.append(e)
        assert any(not(e.get('flag') or e.get('nowinter') or e.get('first')) for e in L),(f,k)
        out[f][k]=L
assert len(out)==15
json.dump(out,open('tester/pregfolk.json','w'),ensure_ascii=False,indent=0)
print('pregfolk ok')
