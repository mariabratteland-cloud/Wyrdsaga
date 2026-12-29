"""Love and many lovers: *_raw.json (as ChatGPT wrote them) + the corrections after ChatGPT's report, part 10 -> *.json"""
import json,re
R='/mnt/project-files/dnd-spill/design/scenes/'
D={}
for p in('love','manylovers'):
    t=open(R+p+'_raw.json').read()
    # the net maker shared the id "ask" with the musician Ask Reedpipe in the village
    D[p]=json.loads(re.sub(r'\{ask\.','{netmaker.',re.sub(r'"ask"','"netmaker"',t)))
S={s['id']:s['steps'] for d in D.values() for s in d['scenes']}
Q={s['id']:s for d in D.values() for s in d['scenes']}
def ed(s,k,*pairs):
    t=json.dumps(S[s][k],ensure_ascii=False)
    for a,b in pairs:
        a,b=(json.dumps(x,ensure_ascii=False)[1:-1] for x in(a,b));assert t.count(a)==1,(s,k,t.count(a),a);t=t.replace(a,b)
    S[s][k]=json.loads(t)
def eff(s,k,i,w='win'): return S[s][k]['choices'][i][w].setdefault('effects',{})
def nobond(s,k,i,w='win',f=None):
    e=eff(s,k,i,w);assert e.get('people'),(s,k,i,w);assert not f or f in e.get('flags',[]),(s,k,i,e);e.pop('people')
def flag(s,k,i,w,*f): eff(s,k,i,w).setdefault('flags',[])[:0]=f
def drop(s,k,i,w,*f): eff(s,k,i,w).setdefault('drop',[]).extend(f)
def extra(s,k,text,**x): S[s][k].setdefault('extra',[]).append({**x,'text':text})
def C(t,text,flags=(),next=None,k='talk',req=None,**e): return{'t':t,'k':k,'req':req,'roll':None,'win':{'text':text,'effects':{**({'flags':list(flags)} if flags else {}),**e},'next':next},'lose':None}
def roll(c,stat,text,flags=(),dc=12,next=None,**e): c['roll']={'stat':stat,'dc':dc};c['lose']={'text':text,'effects':{**({'flags':list(flags)} if flags else {}),**e},'next':next};return c
N='netmaker'
# ==== love: a no changes nothing between them
nobond('blue_ears','awning',2,f='rim_friend');nobond('room_for_a_chair','tide',2,f='ask_refused');nobond('a_missing_beat','door',2,f='lind_friend');nobond('no_blue_today','road',2,f='rim_friend')
nobond('a_kind_no','steps',0,'lose');nobond('a_kind_no','steps',1);nobond('a_kind_no','steps',2)
nobond('the_empty_hook','private',3,f='ask_ended');nobond('keys_at_the_belt','claim',2,f='ask_wedding_no');nobond('the_second_coat','lane',2,f='lind_ended');nobond('the_warm_side','lamp',3,f='ask_apart')
drop('the_empty_hook','private',3,'win','ask_lovers');drop('keys_at_the_belt','promise',3,'win','ask_lovers','ask_betrothed');drop('the_second_coat','lane',2,'win','lind_lovers')
# ==== love: the choice says what it leads to
ed('blue_ears','awning',('Braid a pair of wrist ties','Braid matching wrist ties as a courting gift'))
ed('room_for_a_chair','yard',('Wait through the long silence without filling it','Wait for the silence to pass and offer to become lovers'))
ed('room_for_a_chair','point',('Scramble up to see the other side','Climb up together and ask for a kiss'),('Read {netmaker.his} face at the mention of home','Read {netmaker.his} face and offer to be lovers here in the bay'))
ed('room_for_a_chair','work',('Plan a fair division of the catch','Plan the work together, with time left over for courting'))
S['room_for_a_chair']['work']['choices'].append(C('Say you want to work together as friends','{netmaker.name} sets down the needle and looks at it for a while. "Friends, then. I can offer you the same share as the others." You agree on the work, and nobody says anything more about courting. Vigla finds you a pair of dry gloves.',['ask_refused','ask_work','room_for_a_chair_done']))
ed('a_missing_beat','door',('Notice where {lind.his} eyes settle','Look for the right moment to ask {lind.him} for a kiss'),('Ask why tonight matters so much','Ask why tonight matters so much, and offer to wait for {lind.him}'))
ed('a_missing_beat','ringdance',('Keep dancing until the ring breaks','Keep dancing until the ring breaks, and stay with {lind.him} afterwards'))
ed('before_the_boats_go','loft',('"Do you still want the night with me? I do."','"I would still like to spend the night with you. Would you like that too?"'),('Say yes and draw the heavy door shut','Say yes to a night together and draw the door shut'))
# ==== love: small holes
ed('no_blue_today','gate',('Asger comes after the boots wearing a strip of blue cloth as a headband. {rim.name} picks up the cloth. You have','Asger comes after the boots wearing a strip of blue cloth as a headband. He pulls it off and looks at the mark on it. You have'),
 ('You call the warning Duna taught you to give before pouring out hot water.','You call out as Svanhild taught you to do before you pour away wash water.'))
ed('the_second_coat','snow',('{lind.name} leaves the drum on the step and joins you by the frozen trough.','{lind.name} slips the strap of the drum over one shoulder and joins you by the frozen trough.'))
ed('the_empty_hook','vows',('Ketil tries to slip the meadow back into the promise.','Ketil tries to add a meadow that belongs to your whole family.'))
S['the_empty_hook']['terms']['choices'].append(C('Say no to marriage','{netmaker.name} puts the needle away. "Then we have our answer." Vigla gathers up the silver without counting it, which has never happened before. Ketil opens the door, and the families go home without a marriage bargain.',['ask_refused','the_empty_hook_done']))
ed('the_warm_side','bed',('Many winters have passed since your wedding.','Nine winters have passed since your wedding.'))
Q['the_warm_side']['needs']['min_age']=27
# ==== the old courting gifts lead to a question, not to a night
a=S['the_warm_side']['lamp']['choices'][0]['win'];assert a['effects'].pop('intimacy')==N and a['effects'].pop('romance')==N
a.update(text='You offer each gift back in the order it came to you. {netmaker.name} holds the last one for a long time and then takes your hand.',next='gifts',effects={'xp':10})
S['the_warm_side']['gifts']={'text':'"I had forgotten that you noticed such things," says {netmaker.name}. {netmaker.He} moves the lamp down to the floor and takes off the hat. "Would you like to spend the night with me? Not only next to me. You may say no. I will be just as glad that you remembered the needle."','choices':[
 C('Say yes to a night together','You say yes and kiss until the light goes out, and you make love. In the morning the warm stone lies cold on the floor. You have begun courting your spouse again.',['ask_renewed','the_warm_side_done'],romance=N,intimacy=N,people=[{'id':N,'bond':15}]),
 C('Say no, not tonight','"Not tonight," you say. {netmaker.name} nods and puts the hat back on. "Then I will ask you again when the snow has gone." {netmaker.He} moves over so that you can both lie on the warm side. It is the first night in weeks that you fall asleep at the same time.',['ask_not_tonight','the_warm_side_done']),
 C('Ask to stay awake and talk a little longer','You talk until the stone is cold. You talk about the nets, and about Vigla, and what you both thought the first time you saw each other. {netmaker.name} thought that you walked like somebody who had lost a goat. "Had I?" you ask. "Yes," says {netmaker.name}. "It was in our shed."',['ask_talked','the_warm_side_done'],people=[{'id':N,'bond':8}])]}
# ==== a wedding that was put off comes back
for s,k,i,w in(('the_empty_hook','terms',2,'win'),('keys_at_the_belt','claim',1,'win'),('keys_at_the_belt','claim',1,'lose'),('keys_at_the_belt','promise',4,'win')):
    flag(s,k,i,w,'ask_put_off');drop(s,k,i,w,'six_at_the_table_done')
cast=json.loads(json.dumps(Q['keys_at_the_belt']['cast']));DN='six_at_the_table_done'
new={'id':'six_at_the_table','title':'Six at the Table','adult':True,'where':['farm'],'season':['any'],'time':['day'],'needs':{'flags':['ask_put_off'],'not_flags':[DN,'ask_married','birk_only'],'state':['lover'],'min_age':18},'cast':cast,'start':'stool','steps':{
 'stool':{'text':'You and {netmaker.name} agreed to wait, and now the waiting is over. This morning {netmaker.he} carries the old stool with your mark on it across the yard and puts it down beside {netmaker.his} own.\n\n"I have counted the days," says {netmaker.name}. "Vigla has counted them too, and she came to the same number. We said that we would speak about marriage again. I still want to marry you. But I would like to hear what you want now, and not what you wanted then."\n\nBehind the corner of the house somebody is breathing. It is Vigla. She is trying to do it quietly.','choices':[
  C('Say yes, and ask for a small wedding at your own table','"Yes," you say. "But only the people who can sit round our table." {netmaker.name} looks at the table through the door and counts under {netmaker.his} breath. "Six," {netmaker.he} says. "If nobody eats with their elbows." From behind the house comes the sound of a cousin running to fetch her good shawl.',next='table',req={'flags':['keys_at_the_belt_done']},people=[{'id':N,'bond':10}]),
  C('Say yes, and let the families set the day','"Yes," you say. {netmaker.name} sits down on the stool, and it is the wrong one, and {netmaker.he} does not notice. Vigla comes round the corner with the day already chosen. Ketil hears the news by evening and begins to practise his speech on the hens.',['ask_betrothed',DN],req={'flags':['ask_put_off'],'not_flags':['keys_at_the_belt_done']},drop=['ask_put_off'],romance=N,people=[{'id':N,'bond':12}]),
  C('Say you want to stay lovers without a wedding','"I want you," you say. "I do not want a wedding." {netmaker.name} thinks about it for as long as it takes to mend a small hole. "Then the stools can stand here all the same," {netmaker.he} says. "It was the sitting I wanted most." Behind the corner Vigla lets out a very long breath and goes home to put the silver away.',['ask_still_lovers',DN],drop=['ask_put_off','ask_betrothed'],romance=N),
  C('Say no, and that it is over between you','You tell {netmaker.him} as kindly as you can. {netmaker.name} looks out at the bay, and then at the two stools. "Thank you for saying it while we were sitting down," {netmaker.he} says. {netmaker.He} asks if you want to keep yours. It is a good stool. You carry it home by the long way.',['ask_ended',DN],drop=['ask_put_off','ask_betrothed','ask_lovers'])]},
 'table':{'text':'Six people fit round the table, but the door has to stay open so that Ketil can have his back outside. Vigla has one end, and the sail maker has the other. The cook from the big wedding has come too, because nobody had the heart to tell her that she was not a relative. There is one jug of ale, one loaf, and a fish that {netmaker.name} caught this morning.\n\nThe key of the house lies on a piece of red wool beside the butter.\n\n{netmaker.name} stands up and bumps {netmaker.his} head on the lamp. "I want to marry you," {netmaker.he} says, with one hand on the sore place. "Do you want to marry me? There are only four people to run away from, and one of them is stuck in the door."','choices':[
  roll(C('Say yes and tie the wedding knot round the key','You say yes. Your fingers tie the red wool round the key and round both your wrists, and it holds. {netmaker.name} kisses you across the butter. The ale goes round the table three times before anybody remembers the fish. You are married, and every single guest could hear it.',['ask_vows','ask_married',DN],k='do',drop=['ask_put_off'],romance=N,people=[{'id':N,'bond':15}]),'DEX','You say yes. The knot slides off, and the key falls into the fish. {netmaker.name} fishes it out again. "Now it will always find its way back to the sea," says Vigla, and for once she calls it a good sign. You are married, and the key smells of cod until autumn.',['ask_vows','ask_married',DN],drop=['ask_put_off'],romance=N,people=[{'id':N,'bond':10}]),
  roll(C('Say yes and ask each guest for one short wish','You say yes. The cook wishes you dry wood. Vigla wishes you a full count. Ketil stands up, opens his mouth, looks at you, and says, "Be kind." Then he sits down again, and his eyes are wet. It is the best speech he has ever made. You are married before the bread is cold.',['ask_vows','ask_married',DN],drop=['ask_put_off'],moral={'honor':2},people=[{'id':N,'bond':12}]),'CHA','You say yes. The cook wishes you dry wood. Vigla wishes you a full count. Ketil wishes you eleven things, and the fifth has a story in it. By the end the fish is cold, and {netmaker.name} is asleep with {netmaker.his} head on your shoulder. But you are married. Ketil says so himself, somewhere in the ninth wish.',['ask_vows','ask_married',DN],drop=['ask_put_off'],people=[{'id':N,'bond':8}]),
  C('Say no, not today','You look at the key, and you cannot say it. {netmaker.name} sees it before you have found the words. "Then it is a dinner," {netmaker.he} says, and sits down beside you. "It is a good fish. It would be a shame to waste it." Nobody asks you anything. Vigla cuts the bread, and she gives you the end piece, which is the best one.',['ask_wedding_no',DN],drop=['ask_put_off'])]}}}
L=D['love']['scenes'];L.insert(next(i for i,s in enumerate(L) if s['id']=='the_warm_side'),new)
for s in L:
    if 'birk_only' not in s['needs']['not_flags']: s['needs']['not_flags'].append('birk_only')
# ==== many lovers: a_fair_question
f='a_fair_question'
nobond(f,'sail',3);nobond(f,'work',2);nobond(f,'loft',2,f='frek_refused');eff(f,'truth',0).pop('romance')
ed(f,'sail',('You know why a night hidden from other lovers would hurt {frek.him}.','You know why a night kept secret would hurt {frek.him}.'))
ed(f,'truth',('You tell {frek.name} plainly about your other loves and any promises still standing.','You tell {frek.name} plainly whether you have other lovers, and what you have promised them.'),
 ('Your other loves will hear from you directly.','If anybody shares your life, you can tell them yourselves at dawn.'),('to the people who share your life. You both say yes.','to everybody who ought to hear the news first. You both say yes.'),
 ('Rumour will reach your other loves before your own words do.','A rumour may be out on the water before your own words are.'))
ed(f,'loft',('Stay and greet the early crews together at dawn','Say yes to a night together and meet the crews at dawn'),('Stay and compose a morning verse together','Say yes to a night together and make a verse in the morning'),
 ('You tell the people who share your life about the night yourselves. Every partner hears the truth directly.','Nobody who shares your life has to hear about the night from somebody else. They hear it from the two of you.'),
 ('Your other loves hear the song before your account.','If anybody shares your life, they have heard the song before they hear you.'),
 ('You tell your partners the truth. The coast','You tell the truth to everybody who has a right to it. The coast'),
 ('Your partners hear the truth and the harbour master bans you','You tell the truth to everybody who has a right to it, and the harbour master bans you'),
 ('You walk down together and tell the people who share your life how the evening ended.','You walk down together and say good night by the boats.'))
ed(f,'seam',('Ask what the sailor knows about the sale','Ask the sailor how his crew got the red border'),('He keeps looking at the shed whenever money comes up. You ask whether the owner paid him to keep quiet. He shows you the silver','He keeps looking at the shed while he answers. The owner of the shed sold them the border, he says at last, and paid him to keep quiet about it. He shows you the silver'))
# ==== pear and saddle: they have both hoped for the same winter; nobody has to have promised anything
p='pear_and_saddle'
ed(p,'pear',('Your lovers sit down to compare what you promised them.','Your lovers sit down to compare their plans for your winter.'),('Everyone within reach of a rolling pear knows you have made promises that clash.','Everyone within reach of a rolling pear knows that two people are counting on you for the same winter.'),('Ask the drummer for the tune you danced to','Ask the drummer for the fastest tune in the hall'))
ed(p,'table',('{birk.name} snaps the spoon. "I asked for winter help with the trees. Did you hear a word after I said bed?"','{birk.name} snaps the spoon. "I meant to ask for help with the trees this winter. This one meant to ask for help with the horses. We have picked the same days. Did you hear a word after I said bed?" The broken end of the spoon catches the rim. The bowl tips towards the singer on the next bench.'),
 ('You can keep both promises of work if the snow holds off until the herd moves.','You can do both jobs if the snow holds off until the herd moves.'),('Your winter promises have become the evening entertainment.','Your winter has become the evening entertainment.'),
 ('The hall has found a song in your double promise.','The hall has found a song in your double winter.'))
ed(p,'yard',('"I left a row of trees standing because you said you wanted to see them flower. Do you remember which row?"','"I kept a row of trees for us. Do you remember which row?"'))
ed(p,'trees',('You keep your promise to help and earn another winter welcome.','You have helped to the last basket, and you have earned another winter welcome.'))
# ==== a longer table
h='a_longer_table'
ed(h,'table',('Name your other loves and all your family','Name all your family and everybody else you love'))
ed(h,'pledge',('You both name your duties to other partners. Word goes home to each of them.','You both name any promises you have already made. Everybody who needs to hear about your plans receives word.'),('Say yes to both and keep the long morning watch','Say yes to a night together and to planning a family'))
S[h]['pledge']['choices'].insert(1,C('Say yes to a night together without making a family promise','"I want tonight, {hald.name}," you say. "I am not ready to promise a household." {hald.name} nods. "Then tonight is what we have agreed to." You make love and leave the question of a family open. In the morning {hald.he} lets you win the crust.',['hald_night','a_longer_table_done','new_love_reported'],romance='hald',intimacy='hald',people=[{'id':'hald','bond':10}]))
# ==== the dry bowl and the keel
b='the_dry_bowl'
ed(b,'harbour',('Tear your mark from the sail at her request','Ask if she wants your mark torn from the sail'),('Tinna hears from the doorway and starts crying.','Tinna comes to the doorway in time to hear the last name, and she starts crying.'),
 ('She rolls the sail tight and ties it with a piece of old rope. "I know. I came for the truth. I have it."','You tell her that the message reached you before the ship sailed, and that you chose the voyage anyway. "I cannot give you those years back," you say. She rolls the sail tight and ties it with a piece of old rope. "I know. I came for the truth. I have it."'))
k='half_a_keel'
ed(k,'cut',('Show them the name you carved beside yours','Remind Ulv how you recognised Yrsael before witnesses'),('You ask Yrsael for the bowl. She unwraps it and holds the names up to the light. Ulv runs his thumb across your cuts and sits down hard on a block. He has proof that you recognised his sister before this quarrel began.','You ask Yrsael to name the people who heard your promise. Tinna repeats what you said before them, word for word. Ulv sits down hard on a block. He knows that you recognised his sister before this quarrel began.'),
 ('Tinna repeats the story of the freight money.','Tinna tells the yard why you stayed away, and what you refused Yrsael when she asked.'),('Tinna takes the saw from Yrsael while the yard enjoys','Tinna pulls the saw clear of the keel and lays it beside Yrsael while the yard enjoys'))
ed(k,'kin',('Yrsael lowers the saw.','Yrsael lets go of the saw.'),('She follows the sail with her eyes too.','She is watching a sail that clears the point.'))
ed(k,'yard',('The trader has taken payment twice for the same timber.',"The trader took Ulv's silver for the oak and never paid Yrsael for sending it."))
# ==== the painter, the foster home, the song, the orchard
r='the_red_shields'
for i,w in((0,'win'),(1,'lose'),(2,'win')): assert S[r]['wall']['choices'][i][w]['next']=='paint';flag(r,'wall',i,w,'vig_told')
extra(r,'kin','{vig.name} rubs at the red paint. "I drew a wedding party on the board, because my uncle gave me twice the silver for it," {vig.he} says. "I should have told you."',**{'not':'vig_told','first':1})
drop(r,'kin',2,'win','vig_lovers')
t='two_smoke_holes'
ed(t,'boots',('Offer the safe road past the stone troll',"Offer the high road past Hallveig's sisters"))
ed(t,'hearth',('Brandulv wants to foster Eydun on the farm. Salka offers to teach her by day.',"You all gather at Brandulv's farm. A piglet follows Eydun to the hearth and settles beside her boots. Brandulv wants to foster her here. Salka offers to teach her by day."))
v='the_same_song_twice'
ed(v,'clay',('They both thought you made it for them alone.','They both know the old tune for calling pigs home. But each of them thought that you had made the last two lines for them alone.'),('Admit where you learnt the tune','Admit that you use the same two lines for them both'),
 ('You sing the old tune for calling pigs home and show where you changed the words.','You sing the old tune for calling pigs home and show where you put in the two lines, and how little you changed them.'))
ed(v,'verse',('The traders stop packing to listen.','The traders stop packing to listen. A woman who sells onions brings her mule closer. "We can both sing," she says. The mule lifts its head.'),('The hearing ends in laughter and both invite','The singing ends in laughter and both invite'))
ed(v,'allies',('The lovers have agreed to tell each other when you visit.','The lovers have agreed to share a stall at the next market. The first two beams already lie beside the pots. They have also agreed to tell each other when you visit.'),('{mild.name} paints your clay face on the back for luck.','{mild.name} paints a face with your nose on the back for luck.'))
nobond(v,'allies',2,f='clay_against');drop(v,'allies',2,'win','mild_lovers','ravn_lovers')
o='the_whole_morning'
ed(o,'road',('You can decide what to keep without promising anyone a fixed home.','{birk.name} has heard it too, and begins to put your things in a heap of their own.'))
for s2,i,w in(('past',0,'lose'),('past',1,'lose'),('road',0,'lose'),('road',1,'win'),('last',0,'lose'),('last',1,'lose')): assert S[o][s2]['choices'][i][w]['next']=='free';flag(o,s2,i,w,'birk_no_answer')
for s2,i in(('past',2),('last',2)): drop(o,s2,i,'win','birk_no_answer')
S[o]['free']['choices'].append(C('Ask to give your answer before you divide the gifts','You set the gifts down. "I have not answered you yet," you say. {birk.name} looks at the spoons for a long time, and at last {birk.he} nods. "No," {birk.he} says. "I answered for you. Then answer me."',next='word',req={'flags':['birk_no_answer']},drop=['birk_no_answer']))
for i,w in((0,'win'),(1,'win')): drop(o,'word',i,w,'ask_lovers','ask_betrothed','ask_married','ask_put_off','eld_lovers','vig_lovers','mild_lovers','ravn_lovers','lind_lovers','rim_invited')
drop(o,'word',2,'win','birk_lovers')
for i in range(3):
    for w in('win','lose'):
        if S[o]['free']['choices'][i].get(w): drop(o,'free',i,w,'birk_lovers')
for q,d in D.items():
    t=json.dumps(d,ensure_ascii=False);assert '{ask.' not in t and '"ask"' not in t
    d=json.loads(json.dumps(d).replace('"woman": "Eldrid"','"woman": "Eldbjorg"'))   # another Eldrid lives in Alder Bay
    json.dump(d,open(R+q+'.json','w'),ensure_ascii=False,indent=1);print(q+':',len(d['scenes']),'scenes')
