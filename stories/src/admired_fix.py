"""tosteadmired_old.json + rewritten scenes from ChatGPT (tosteadmired2_raw.json, later tosteadmired3_raw.json) -> tosteadmired.json. My corrections are kept here."""
import json,os
R='/mnt/project-files/dnd-spill/design/scenes/'
raw=open(R+'tosteadmired2_raw.json').read()
def sub(a,b):
    global raw
    a,b=(json.dumps(x,ensure_ascii=False)[1:-1] for x in(a,b))
    assert raw.count(a)==1,(raw.count(a),a); raw=raw.replace(a,b)
# the story can start at any time of the year
sub("At the spring feast in Alder Bay,","At the feast in Alder Bay tonight,")
sub("I was hoping to keep it till the spring.","I was hoping to keep it a little longer.")
sub("There's still enough light in the summer night to see","There's still enough light in the sky to see")
sub("with half an apple for you","with a piece of cheese for you")
sub("with a berry held between","with a hazelnut held between")
# Drifa may be free already
sub("Drifa is a thrall in the hall. He expects her to eat there while she waits","Drifa came to this hall as a thrall, a servant without freedom. He expects her to eat down there while she waits")
# plainer
sub("I hear you live with someone who could find us work till dark. I'd ask you for a shorter day but I've run out of bark.","I made this spoon to say hello. I walked up here before the lark. I had some more to say to you, but now I've got no room or bark.")
sub("At the kitchen door Bergny makes way","At the door Bergny makes way")
new={s['id']:s for s in json.loads(raw)['scenes']}
if os.path.exists(R+'tosteadmired3_raw.json'): new.update({s['id']:s for s in json.load(open(R+'tosteadmired3_raw.json'))['scenes']})
d=json.load(open(R+'tosteadmired_old.json'));d['scenes']=[new.get(s['id'],s) for s in d['scenes']]
S={s['id']:s['steps'] for s in d['scenes']}
st=S['ta_ladle']['pea'];st['alt']=[{'flag':'ho_drifa_free','text':st['text'].replace("bring her a good deal of the silver she needs to buy her freedom","bring her enough silver for a drum of her own")}]
assert st['alt'][0]['text']!=st['text']
# ---- ChatGPT's report, part 6 (28.12)
def ed(s,k,*pairs):
    t=json.dumps(S[s][k],ensure_ascii=False)
    for a,b in pairs:
        a,b=(json.dumps(x,ensure_ascii=False)[1:-1] for x in(a,b));assert t.count(a)>=1,(s,k,a);t=t.replace(a,b)
    S[s][k]=json.loads(t)
ed('ta_ash_tree','duck',("On the lid of the box and under the duck's wing the birds have the same long feet. Even the little toe turned back on itself is there.","She takes everything out and lifts the lining. In one corner there is an old wooden peg. The bird cut into its head has the same long feet as the one under the duck's wing. Even the little toe turned back on itself is there."),
 ('"Well, I\'ve got this much of it."','"Well, I\'ve got this much of it." There was something cut into the end of it once. It is so worn that neither of you can see what.'))
ed('ta_sun','pail',("There's a knock at the open door.","Beside the pail lies a second parcel, long and narrow, wrapped in a piece of linen. Your aunt has managed to leave that one alone. So far.\n\nThere's a knock at the open door."))
for st in S['ta_sun'].values(): # the comb is yours, however the story of it ends
    for c in st['choices']:
        for w in('win','lose'):
            e=(c.get(w)or{}).get('effects')or{}
            if 'ta_sun_done' in(e.get('flags')or[]): e['gear_add']=['Dark horn comb']
ed('ta_cap','gate',("You had no way of knowing who was coming and going.","You had no way of knowing that it was me, or who had been at your gate."))
def eff(s,k,i,w='win'): return S[s][k]['choices'][i][w]['effects']
eff('ta_cap','road',1)['flags'].insert(0,'ta_keep_away') # he keeps away from the farm until the hero asks him there
eff('ta_ladle','meeting',0)['drop']=['ta_keep_away'];eff('ta_two_packs','hill',2)['drop']=['ta_keep_away']
w=S['ta_ladle']['pea']['choices'][1]['win'];w['text']+='\n\nDrifa counts the silver twice. Then she closes her hand around it. "That brings the day a good deal nearer," she says. For once she has forgotten to make a joke.'
w['effects'].update(flags=['ta_drifa_saddle'],alt={'flag':'ho_drifa_free','from':'That brings the day a good deal nearer','text':'Drifa counts the silver twice. "That will be a drum that nobody has ever hit before me," she says, and closes her hand around it.'})
ed('ta_spare','fish',('"Come inside. Both of you. Bring the water." He lifts the jaw. As Drifa rocks the bowl again he opens a little door',
 '"Come and look," he says, and lifts the jaw for you. "Drifa, would you keep the water moving out there?" You crawl in beside him. As Drifa rocks the bowl again he opens a little door'))
ed('ta_spare','tide',('Give the fish a fit of hiccups and let it bring the boat up by mistake','Give the whale a fit of hiccups and let it bring the boat up by mistake'),('You give the fish its first hiccup with a knock under its wooden chin.','You give the whale its first hiccup with a knock under its wooden chin.'))
ed('ta_spare','rescue',("All those times I've taken the roof off the whale to get that boat inside. He never told me it could do that.","All those times I've had to turn the boat on its side and push the mast through that little door first. He never told me it could do that."))
# asked to keep away from the farm: then he asks his question by the well, and only the hero can open the gate again
hay=next(s for s in d['scenes'] if s['id']=='ta_hay');hay['needs']['not_flags'].append('ta_keep_away')
def ch(t,x,nx=None,k='talk',**e): return {'t':t,'k':k,'win':{'text':x,'effects':e,**({'next':nx} if nx else {})}}
tb=lambda n:[{'id':'toste','bond':n}]
ask={'id':'ta_ask','title':'On the Other Side of the Well','adult':True,'where':['village'],'season':hay['season'],'time':['day'],
 'needs':{'flags':['ta_ladle_done','ta_keep_away'],'not_flags':['ta_hay_done','ta_end'],'state':[],'min_age':18,'hero':'toste_love'},
 'cast':[json.loads(json.dumps(hay['cast'][0])),json.loads(json.dumps(next(c for s in d['scenes'] for c in s['cast'] if c['id']=='drifa')))],'start':'well','steps':{
 'well':{'pic':'p1_2','text':"""Toste and Drifa are carrying a bench past the well. When he sees you he puts his end down. Drifa's end is still up in the air. "I can hold this all day," she says. "No, I can't."

He helps her set it down, and then he dries his hands on his tunic and stays where he is, on the other side of the well. "I said I'd leave the farm to you," says Toste. "I meant it. I've gone round by the beach every time. I know that beach very well now."

He turns the rope of the bucket between his fingers. "There's something I'd like to ask you. Would you walk a little way with me? Here on the road, where everybody can see us?" Behind him Drifa sits down on the bench. It has a very good view.""",'choices':[
  ch('Walk with him along the road','You go round the well, to his side. He looks at the place where you were standing, and then at the place where you are standing now. "That went much faster than I thought it would," says Toste.\n\n"Shall I come along and carry something?" asks Drifa. "No, thank you," you both say. She lies down on the bench with her hands under her head. "Then I\'ll be here," she says. "Somebody has to guard it."','road',people=tb(6)),
  ch('Tell him that he may come to the farm again, and that there is hay to turn','"At the farm?" says Toste. "At the farm," you say. "In through the gate. I\'m asking you to." He has to think about it for a moment, to be sure that he heard it right. "I\'ll bring a rake," he says. "We have rakes." "I\'ll bring one anyway. I\'d like to have something to hold on to."\n\nHe bows, and walks off towards the beach out of old habit. Then he stops, turns round, and goes up the road past your farm instead. He walks very straight. "He forgot to ask his question," says Drifa. "He\'ll have to do it over the hay."',drop=['ta_keep_away'],people=tb(10)),
  ch('Give him a kind no before he asks, and say goodbye','"Ah," says Toste. He lets go of the rope. "Thank you for telling me here, and not letting me walk all the way to the bend first." He smiles a little, and it is a real one. "I\'m glad I met you. I\'m even glad I met the tree."\n\nHe says goodbye, and then he takes his end of the bench, because it has to be carried anyway. Drifa takes hers. She doesn\'t make a joke. A bit down the road you see her say something to him, and he nods.',flags=['ta_kind_no','ta_goodbye','ta_end','ta_hay_done'],moral={'honor':2})]},
 'road':{'pic':'p1_2','text':"""You walk in the middle of the road, slowly, past the last of the houses. Two women with a basket say good day. A little later they come past again, from the same side. "They must have forgotten something," says Toste.

At the old gravestone by the bend he stops. "I wrote that verse about the sun because I thought you were beautiful. I still do. And I'd like to court you. I'd like to come to your gate and ask for you by name, if you'll have me there. If you won't, then this is where I say thank you for the walk."

This close you can see the little green flecks in his grey eyes. "I'd like to kiss you as well," he says. "But that's another question. You can say yes to one of them and no to the other. I won't be hurt. I'll only be very red.\"""",'choices':[
  ch('Say yes to both, and tell him that the gate is open to him again','"Yes," you say. "And yes. And use the gate." He had got ready for one answer, and now there are three. "Could you say the middle one again?" says Toste. You say it again. He puts his hand against your cheek, as carefully as if it might ring, and then he kisses you.\n\nIt takes a good while. When you look up, the two women are standing by the bend with their basket. They have stopped pretending. "Good DAY," says one of them, deeply moved. Toste bows to her. He is still holding your hand, and he goes on holding it all the way to your gate. There he stops, and wipes his feet, out on the road.',flags=['ta_courting','ta_first_kiss','ta_hay_done'],drop=['ta_keep_away'],did='ta_hay',romance='toste',people=tb(15)),
  ch('Say yes to courting and to the gate, but save the kiss','"Then I\'ll save mine, too," says Toste. "It\'ll keep. I\'ve had it since the feast." You hold out your hand, and he takes it, and you walk back the same way. It is a much shorter road than it was.\n\nYou stop outside your farm. He looks at the gate as other people look at a king\'s hall. "May I?" he asks. "You may," you say. He opens it, goes in, shuts it after him, and stands there in your yard with his cap in his hand. "Good evening," he says to the hens. "My name is Toste. I\'ve been invited."',flags=['ta_courting','ta_slow','ta_hay_done'],drop=['ta_keep_away'],did='ta_hay',romance='toste',people=tb(12)),
  ch('Say no to both, and wish him well','He nods a few times. He is red, just as he said that he would be. "I\'m glad I asked," says Toste. "I\'d have gone round and round on that beach for the rest of my life." He thanks you for the walk, and he means it.\n\nYou shake hands by the gravestone. He goes on along the road, and you go home. When you pass the well, Drifa is still lying on the bench. She looks at you, and moves her feet, so that there is room for one more.',flags=['ta_kind_no','ta_goodbye','ta_end','ta_hay_done'],moral={'honor':2})]}}}
S['ta_ask']=ask['steps'];d['scenes'].insert(d['scenes'].index(hay),ask)
# ---- ChatGPT's report, part 7
# he was asked to keep away from the farm: a wet Toste stays on the beach until the hero opens the gate
S['ta_two_packs']['farm']['alt']=[{'flag':'ta_keep_away','pic':'p4_3','text':"""The others start carrying the boards up the lane. Toste stays where he is, on an upturned boat, with the water running out of his boots. Bergny has gone up the road before she sees that he isn't coming.

"It's your gate," he says to you. "You asked me to leave the farm to you, and I will. I'm not made of salt. I'll dry here just as well." His teeth are chattering, so it takes him some time to say it.

Drifa has stopped beside you with a board over her shoulder. "There's a room over the net shed that nobody uses," she says. "I'm only mentioning it." Toste wrings out his cap. "I was going to ask you to come east with me," he says. "I still am. But first I wanted you to know that I hadn't forgotten.\"""",'choices':[
  ch('Tell him that he may come in through the gate again, and dry himself by the fire','"Through the gate?" says Toste. "Through the gate," you say. "I\'m asking you to." He gets up. He squelches. He walks beside you all the way up the lane, and when he gets to the gate he stops, takes hold of it, and looks at you once more to be sure. You nod.\n\nBergny puts him down by the fire with a blanket over his head. "You can have the room in the barn," she says to the blanket. "When you\'re home." It is quiet under there for a while. "Home," says the blanket. He hangs his cap on the peg beside yours, and it drips on the floor until the next day.',flags=['ta_home_friend','ta_end','ta_two_packs_done'],drop=['ta_keep_away'],people=tb(12)),
  ch('Help him and Drifa make the room over the net shed ready, and stay to learn the drum','It smells of tar and old cod. You sweep, Toste mends the shutter, and Drifa carries up a bed that she says nobody will miss. When the fire is lit he hangs his cloak in front of it, and it steams like a pot. "I\'ve got a door," says Toste. "In a village. I can see your roof from here. I shan\'t go any closer than that until you say so."\n\nDrifa gives you her second pair of sticks. The players are going to have their school down here, she has decided, beside the boats. You learn one beat that evening, and you learn it wrong, and Toste says that it\'s much better that way. When it gets dark you walk home alone, in peace, and behind you somebody is still practising your mistake.',flags=['ta_school','ta_end','ta_two_packs_done'],people=[{'id':'toste','bond':8},{'id':'drifa','bond':12}]),
  ch('Take the road east with him, as he asked','"Now?" says Toste. "When your boots are dry," you say. It takes until the next morning. Bergny comes down to the beach with your pack and far too much bread, and she holds on to you for longer than she had planned to.\n\nHe walks on the outer side of the road, where the wind is. "I\'d like to say something while I\'m too cold to be shy," says Toste. "You\'re the best friend I\'ve got." He sneezes. "I\'d like some of that bread now."',flags=['ta_road','ta_end','ta_two_packs_done'],people=tb(15))]}]
ed('ta_two_packs','water',("The rest of you can bring those boards up to my barn. There's been quite enough sailing for me.","The rest of you can bring those boards up to my barn. There's been quite enough sailing for one day."))
# a no does not change the bond, and a wedding that did not happen is no longer planned
for k in('fire','lamp'):
    for c in S['ta_verse'][k]['choices']:
        if c['t'].startswith(('Ask for a little time','Say no to the kiss')): c['win']['effects'].pop('people')
for c in S['ta_good_door']['outside']['choices']: c['win']['effects']['drop']=['ta_engaged']
# the little boat got a crack in it: the race of the little boats remembers that
for c in S['ta_good_door']['chest']['choices']:
    for w in('win','lose'):
        if c.get(w): c[w]['effects']['flags'].insert(0,'ta_m_boatcrack')
eff('ta_cap','road',0)['flags'].insert(0,'ta_logs')
ed('ta_missing_oar','lock',('Put your own silver down for the pin so Drifa can go with her drum','Give Snari your purse as a pledge for the pin, so Drifa can go with her drum'),
 ('Snari takes the silver and Drifa gets her drum aboard the ferry.','Snari weighs your purse in his hand. "And your word for the rest," he says. He gets it. Drifa carries her drum aboard the ferry.'),
 ('He offers to keep your silver towards a trip across the bay. Oddveig holds out her hand. "Try again."','He offers to keep your purse towards a trip across the bay. Oddveig holds out her hand. "Try again." He gives it back to you, and nothing is missing.'))
ed('ta_bride_chest','lane',("When it passes behind the hill he stops.","When it passes behind the hill he stops. The iron key that he had made for himself is still lying on the table indoors, beside the little wooden house."))
for x in S['ta_embers'].values(): x['pic']='p4_3'
for i,ks in {'ta_sun':['table'],'ta_verse':['fire'],'ta_bride_chest':['model','goods','answer'],'ta_good_door':['door']}.items():
    for k in ks: S[i][k]['pic']='p1_1'
for i,ks in {'ta_hay':S['ta_hay'],'ta_sun':['road'],'ta_spoon':S['ta_spoon'],'ta_verse':['flowers','step','lamp'],'ta_bride_chest':['lane'],'ta_good_door':['chest','players','outside']}.items():
    for k in ks: S[i][k]['pic']='p1_2'
S['ta_two_packs']['farm']['pic']='p1_3';S['ta_sun']['pail']['pic']='p1_1'
for k in S['ta_missing_oar']: S['ta_missing_oar'][k]['pic']='p4_3'
S['ta_two_packs']['water']['pic']='p4_3';S['ta_two_packs']['hill']['pic']='p4_1'
S['ta_verse']['fire']['fx']='fire'
for k in('gate','road','knife','yard'): S['ta_cap'][k]['fx']='rain'
# the same faces as in the calm story, and a face for whoever is talking
PIC={'bergny':'a7_3','drifa':'a6_2','oddveig':'a7_2','grima':'a1_3','kormak':'a9_4','snari':'a2_3'}
AKA={'ta_first_bench':['stranger=A stranger','The man=The stranger'],'ta_ash_tree':['The man=The man with the fiddle','the man comes=The man with the fiddle'],'ta_bride_chest':['He','he','his','him','His'],'ta_cap':['He','he','his','him','His','a man stops=A man']}
for s in d['scenes']:
    for c in s['cast']:
        if c['id'] in PIC: c['pic']=PIC[c['id']]
        if c['id']=='toste' and s['id'] in AKA: c['aka']=[x if '=' in x else x+'=Toste Fjallsmed' for x in AKA[s['id']]]
json.dump(d,open(R+'tosteadmired.json','w'),ensure_ascii=False,indent=1)
print(len(new),'new scenes of',len(d['scenes']))
