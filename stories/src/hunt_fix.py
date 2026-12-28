"""The man no curse can touch: tostehunt_raw.json (as ChatGPT wrote it) + the corrections after ChatGPT's report, part 8 -> tostehunt.json"""
import json
R='/mnt/project-files/dnd-spill/design/scenes/'
d=json.load(open(R+'tostehunt_raw.json'));S={s['id']:s['steps'] for s in d['scenes']}
def ed(s,k,*pairs):
    t=json.dumps(S[s][k],ensure_ascii=False)
    for a,b in pairs:
        a,b=(json.dumps(x,ensure_ascii=False)[1:-1] for x in(a,b));assert t.count(a)==1,(s,k,t.count(a),a);t=t.replace(a,b)
    S[s][k]=json.loads(t)
def flag(s,k,i,w,f): S[s][k]['choices'][i][w]['effects'].setdefault('flags',[]).insert(0,f)
def extra(s,k,text,**x): S[s][k].setdefault('extra',[]).append({**x,'text':text})
# ---- the inn, the fiddle, the pool
ed('th_ladle','fare',('Charged him for a lesson in playing the string."','Charged him for a lesson in playing the string. Then he went along with the poor sick man Bard was cheating, to see him safely down the mountain."'))
flag('th_ladle','guide',1,'win','th_bard_verse')
ed('th_fiddle','seam',("Embla's mother has cut a name inside. A newer hand has added a line.","Embla's mother has cut a name inside. Below it she has added a line, many years later and not so deep."))
ed('th_fiddle','buyer',('Recognise the voice from the pass',"Listen closely to the stranger's voice"),('You catch the rise of the last note. He gives','He hums while he waits, and you catch the rise of the last note. It is the tune your grandmother taught you. He gives'))
ed('th_pool','bowl',(' She lays a dark cloth over her eyes.',''))
ed('th_pool','dream',('In the pool your grandmother reaches towards the empty stool.','Yngva lays a dark cloth over her eyes. In the pool your grandmother reaches towards an empty stool.'),
 ('Reach for the place where the player ought to be','Reach for the empty stool where the fiddler ought to be sitting'))
# ---- the priest, the hill, the iron ash
flag('th_tongue','screen',0,'lose','th_from_screen');flag('th_tongue','screen',1,'win','th_from_screen')
extra('th_tongue','court','Out in the court Hrolleif has stopped inside a circle of black stones. A bowl of river water shakes on a post beside him. At his feet lies the ring he threw his curse with.',flag='th_from_screen',first=1)
ed('th_tongue','cloth',('The little tongue inside the bell is tied down tight.','The little tongue inside the bell is tied down tight. You turn it over. It rings all the same. He takes a step back.'))
ed('th_hollow','dark',('Above the meadow a strip of daylight grows thin.','She lays a ferry oar in the grass between you. Above the meadow a strip of daylight grows thin.'))
ed('th_price','ash',("You speak of your grandmother's hand reaching into empty air. The man puts down his food at the mention of her name.","You tell him that Yngva looked for the singer in her pool and came up with white hair. When you say your grandmother's name the man puts down his food."))
ed('th_price','price',('Offer him the joke about the priest','Offer him the joke about the wooden mouth and the stew'),
 ('You tell him about the priest on his knees and the man who brought a cushion.','You tell him about the man who confessed to a temple door that he had put all his onions into a stew, to hide the taste of the stew.'))
flag('th_price','ash',0,'lose','th_roots');flag('th_price','ash',1,'win','th_roots')
for k in('wit','iron'): extra('th_price',k,'A root lifts out of the ground. Bard hangs on to it with an iron ring round his ankle, and a ferry pole lies beside him. "I promised my father I would carry the sick without taking silver," he says. "I had hoped everybody had forgotten."',**{'not':'th_roots','first':1})
for c in S['th_price']['iron']['choices']:
    for w in('win','lose'):
        if c.get(w): c[w]['effects']['flags'].insert(0,'th_steinvor_free')
# ---- the players, the wound
ed('th_game','water',('The ford splits round a long island. A branch carries the sound of a fiddle along the water. The other runs close beneath a road where somebody has drawn a tongue in the dust.',
 'The river splits in two round a long island. A loose branch drifts down one side, and the sound of a fiddle comes with it. The other side runs close beneath a road where somebody has drawn a tongue in the dust.'),('The eddy turns the branch round','The current turns the branch round'))
ed('th_game','hill',('You get through with strips of wool hanging from every thorn behind you.','Vala pushes a bundle of linen into your arms before you go. "I will bring the cart." You get through with strips of wool hanging from every thorn behind you.'))
ed('th_stitch','guide',('Get Bard to name the buyer','Ask Bard why anybody would pay to steal a song'))
ed('th_stitch','cloth',('A cart rattles towards the bend below.','A cart stops at the bend below, and Vala climbs up to you. She takes the axe away and works the fiddle bow out of Bard\'s belt. "Good," she says. "Another pair of hands."'))
flag('th_stitch','guide',0,'win','th_bard_told')
for i,w in((0,'lose'),(1,'win')): flag('th_stitch','cloth',i,w,'th_charm')
extra('th_stitch','truth','Bard cannot take his eyes off the closing wound. "I told a sick man that your song could keep him alive," he says. "He paid me to bring it back."',**{'not':'th_bard_told'})
extra('th_stitch','truth','Vala finds a small charm that somebody has sewn into the linen. The red thread has gone quite dull. She pulls it out and puts it in your hand while she looks for the yarrow.',**{'not':'th_charm'})
# ---- the feast, the willow
ed('th_feast','fish',('speaks with the voice of a woman.','speaks with the voice of a woman. A gold ring shines round its tail, held fast by a fine line. "I gave that ring to the river," calls Hrolleif. "I would like it back now."'))
ed('th_feast','water',('Hold the plank until Hrolleif cuts the line','Hold the plank until the river gets its gold'),('The water beats against your arms until the priest lets the gold go for good. The floor settles.','The water beats against your arms until Hrolleif shouts that the river may keep the ring. The gold slips away into the current, and the floor settles.'))
extra('th_willow','reed','An empty red cowhide hangs over the rail of the boat. "Rota let me out!" Steinvor shouts across to you. "She got tired of hearing what I thought of her singing!"',flag='th_ferry_debt',**{'not':'th_steinvor_free'})
ed('th_willow','net',('Ask Steinvor why her father points at her','Ask Steinvor what her father wants her to do with the knot'))
next(c for c in S['th_willow']['song']['choices'] if c['t']=='Sing the verse from the inn')['req']={'flags':['th_bard_verse']}
ed('th_willow','price',('Silver lies in the wet grass. Each piece carries a tooth mark.','Silver lies in the wet grass. You gather it into a piece of cloth. Each coin carries a tooth mark.'))
# ---- the giant, the camp
ed('th_road','print',('He has a deep splinter under his great toe.','A long black nail is buried under his great toe.'))
ed('th_road','actor',('a barbed length of wood catches the light underneath','a barbed iron nail catches the light underneath'))
ed('th_road','giant',('Nobody living can draw it."','Nobody living can draw it while it talks."'))
ed('th_road','foot',('The nail bites through the cord and a flying end catches your jaw. The giant pulls the last bit out himself with a roar','The nail bites through the cord and a flying end catches your jaw. But with its teeth full of rope it cannot say a word. The giant pulls it out himself with a roar'))
ed('th_road','court',("Give the tale your grandmother's voice",'Sing the tale to the slow tune your grandmother taught you'))
ed('th_basin','camp',('When the last basin goes out Toste sits opposite you.','When the last patient has gone back to bed Toste sits down opposite you with the empty basins at his feet.'))
ed('th_basin','care',('Toste takes the empty seat beside you at dawn.','The fire has burned low when Toste takes the empty seat beside you.'))
# ---- love and friendship: a no changes nothing between them, and holding hands is not yet a romance
S['th_love']['light']['choices'][2]['win']['effects'].pop('people')
S['th_love']['walk']['choices'][0]['win']['effects'].pop('romance')
ed('th_love','bow',('"I like the woman who came looking for me. I like her so much I have begun','"I like you. I have liked you since you came looking for me. I like you so much I have begun'))
ed('th_love','friends',('"Friends. I carry the fiddle. She carries the verses I lose."','"Friends. I carry the fiddle. My friend here carries the verses I lose."'))
# ---- the hero gave away the sound of the grandmother's voice
b=S['th_lamps']['bank']
b['alt']=[{'flag':'th_lost_voice','text':'The sick sit wrapped in wet wool. Across the pool a row of lamps moves towards a low bank of gravel. Vala counts the heads beside you again. "All here. So who in the wide world is carrying those?" From the gravel a woman calls you home, by the name that only your grandmother used. You gave away the sound of her voice under the iron ash. You cannot tell if this is it.'}]
S['th_lamps']['bank']['choices'][0]['win']['effects']['alt']={'flag':'th_lost_voice','from':'You hear a catch','text':'You cannot remember how your grandmother sounded. But you remember where she stopped for breath, and this woman sings straight through every pause. Across the water you find her youngest sister, long believed lost at sea. She puts down her lamp. "You\'ve got her ears," she says. She sings you the first verse again, slowly, in the way your grandmother used to. Then she takes you home to meet the rest.'}
json.dump(d,open(R+'tostehunt.json','w'),ensure_ascii=False,indent=1)
print('tostehunt:',len(d['scenes']),'scenes')
