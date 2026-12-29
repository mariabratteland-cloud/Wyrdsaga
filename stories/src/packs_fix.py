"""Folktales, everyday life and first meetings: *_raw.json (as ChatGPT wrote them) + the corrections after ChatGPT's report, part 9 -> *.json"""
import json,re
R='/mnt/project-files/dnd-spill/design/scenes/'
D={p:json.load(open(R+p+'_raw.json')) for p in('folktales','everyday','firstmeetings')}
# ---- people who shared an id with somebody else in the stories get a name and an id of their own (scene: old, new)
for s,a,b in(('the_weight_of_land','Vigdis','Geirlaug'),('goose_in_court','Runa','Arnbjorg'),('goose_in_court','Styr','Geirstein'),('bread_by_the_ell','Aslak','Bergthor'),('night_shift','Frida','Asny'),
 ('a_cut_of_the_road','Una','Asbjorg'),('sleeping_dogs','Svala','Herdis'),('the_first_wake','Aud','Hallbjorg'),('the_quiet_end','Dagny','Thorhalla'),('the_hole_in_the_door','Ragna','Torhild')):
    for d in D.values():
        for i,x in enumerate(d['scenes']):
            if x['id']==s:
                t=json.dumps(x,ensure_ascii=False);n=len(re.findall(rf'\b{a}\b',t));assert n>3,(s,a,n)
                d['scenes'][i]=json.loads(re.sub(rf'\b{a.lower()}\b',b.lower(),re.sub(rf'\b{a}\b',b,t)))
S={s['id']:s['steps'] for d in D.values() for s in d['scenes']}
def ed(s,k,*pairs):
    t=json.dumps(S[s][k],ensure_ascii=False)
    for a,b in pairs:
        a,b=(json.dumps(x,ensure_ascii=False)[1:-1] for x in(a,b));assert t.count(a)==1,(s,k,t.count(a),a);t=t.replace(a,b)
    S[s][k]=json.loads(t)
def flag(s,k,i,w,f): S[s][k]['choices'][i][w]['effects'].setdefault('flags',[]).insert(0,f)
def extra(s,k,text,**x): S[s][k].setdefault('extra',[]).append({**x,'text':text})
def alt(s,k,i,w,f,text): S[s][k]['choices'][i][w]['effects']['alt']={'flag':f,'text':text}
ed('the_hole_in_the_door','ride',('long grey hair','long dark hair'))          # as she is drawn
# ---- first meetings: a no costs nothing, and a choice that makes two people lovers says so before it is taken
S['fm_birk']['thread']['choices'][2]['lose']['effects'].pop('people')
ed('fm_birk','thread',('Offer a morning among the blossoms and be honest about your travels','Say yes to becoming lovers and promise a morning among the blossoms'),
 ('Promise the winter pruning and ask for a kiss','Say yes to becoming lovers and promise to help with the winter pruning'))
ed('fm_eld','fair',("Bid for the trader's company until the next fair",'Bid for a walk and a kiss, and say you would like to be lovers'))
ed('fm_eld','ford',('Say you want a lover and name your other promises','Say you want to be lovers and name your other promises'),
 ('Invite {eld.him} to sit close and see who laughs first','Say you want to be lovers and invite {eld.him} to sit close for a laughing contest'))
ed('fm_vig','bench',('Say yes and tell {vig.him} honestly what you want','Say yes to the kiss and ask {vig.him} to be your lover'))
ed('fm_vig','blue',('Say yes and ask for a kiss by the open door','Say yes, ask {vig.him} to be your lover and ask for a kiss by the open door'))
ed('fm_birk','ladder',('Up in the branches {birk.name} laughs so hard that a shower of pears comes down. You have','Up in the branches {birk.name} laughs so hard that a shower of pears comes down. Then {birk.he} slides down a rope to help you. You have'))
ed('fm_birk','stake',("The man on the bank offers a winter's worth of silver for the row.","The man on the bank hands over a little stick with his offer cut into it, a winter's worth of silver for the row."),
 ('{birk.name} folds the offer into a belt pouch.','{birk.name} drops the little stick into a belt pouch.'))
T=' {birk.He} picks a late pear, ties a length of red thread round the stem. "In my family this means that somebody has a question."'
ed('fm_birk','stakes',('You agree to return for the trees by the boats when the leaves fall.','You agree to return for the trees by the boats when the leaves fall.'+T),
 ('You know why this grower needs to hear a promise all the way through.','You know why this grower needs to hear a promise all the way through.'+T))
ed('fm_birk','thread',('{birk.name} turns the fruit slowly in {birk.his} hands.','{birk.name} turns a pear with a red thread round the stem slowly in {birk.his} hands.'))
ed('fm_market','clay',('"That was dry enough to sell. To sell."','"That was almost ready for the fire. The fire."'))
ed('fm_market','pots',('You have paid for a clean pot and a very sticky companion.','You have paid for a sticky spoon and made a very sticky friend.'))
# ---- the dry bowl (mother)
b='the_dry_bowl_mother'
ed(b,'grain',('"Our cousin fed you with her own baby.','"Our cousin nursed you and her own baby together.'),('as wages you still owed the farmer','as wages the farmer still owed you'),
 ('She sings the answer under her breath. She was still','"Sixteen," she sings under her breath. She was still'))
ed(b,'door',('Will you say I am your daughter before these people and give me a place beside your other children?"','Will you say I am your daughter before these people and give me my place in your family?"'),('You refuse to divide your goods again.','You refuse to give her a share of your goods.'))
ed(b,'alone',('You take a head of barley from the path and let a grain fall','You take a handful of barley from your belt pouch and let a grain fall'),('You count out your years away with barley from a fallen stalk.','You count out your years away with the barley in your belt pouch.'),
 ('Yrsael marks the missing years with little holes in the dirt.','Yrsael makes little marks beside your hand for the missing years.'))
# ---- folktales
ed('the_shadow_bridge','ledge',('Brand hacks through the rope and drags his brother onto dry stone. The axe rings against the ledge.','Brand hacks through the rope and drags his brother onto dry stone. Then the two of them push the stone in under her arm, until it sits and she can pull her elbow free.'))
ed('leave_room_for_the_door','way',('It fits under the main beam with room for the bearers to turn. Duna measures the gap with a black cord. "Allow for the hands on the handles too." She spreads her fingers to show you.',
 'It would hold up the main beam and leave a gap where the post stands now. Duna measures the gap with a black cord. "The bier would fit. The hands carrying it would not." She spreads her fingers to show you.'))
ed('the_spare_oar','hold',('Yrsa keeps her foot on the red wool.','Beside Yrsa stands a basket of fish with red wool on the handle. The tally stick for the catch is pushed through the wool. She keeps her foot against it.'))
ed('the_spare_oar','shore',('Yrsa steps back from the catch.','Yrsa steps back from the catch. Under the lifted boat there is an empty place on the bench beside Brim.'))
ed('the_spare_oar','shore',('The old woman takes the fish through a crack in the door.','Brim ties the fish together for you with a sailor\'s hitch and makes you tie it again until you can do it. The old woman takes the fish through a crack in the door.'))
ed('butter_underneath','barn',("The knot you saw on Brim's basket takes the strain.",'The knot Brim taught you takes the strain.'))
ed('the_last_hound','stall',('Under the hay the dog rests its chin on your boot.','You try a soft whistle, and the dog crawls out from under the hay and rests its chin on your boot.'))
ed('the_weight_of_land','plough',('Beyond the field stands','A carved boundary stone lies on its side by the plough, pulled out of the ground not long ago. Beyond the field stands'),('round a stone beside the plough','round the stone beside the plough'))
ed('carry_me_a_little','name',('The mark belongs to the hall across the bog. Katla cups rainwater in the broken bowl.','There is a house mark cut into the broken wood. It belongs to the hall across the bog. Katla catches rainwater in her hand and lets it run over the mark.'))
# ---- everyday life
c='a_cut_of_the_road'
ed(c,'post',('Use the market ruling on false weights',"Tell Rolf how you showed up Torun's false weight"),('You tell Rolf what happened when Torun used a hollow weight to pay the porters.','You tell Rolf how you found the hole in Torun\'s silver weight, and how she had to open her purse and pay every porter what was missing.'))
ed(c,'price',('You call out the salt charge and show the porters the light stones.',"You call out the salt charge. The porters weigh a sack with the weights they use at the market, and it is a good deal lighter than Rolf's stones say."))
ed(c,'cart',('At the salt sheds she counts each ring back into the bag.','Beyond the bar, at the first market stall, she counts each ring back into the bag.'))
ed('the_quiet_end','seat',('Arn taps the table. "I cut','Arn puts a small purse on the table and taps it. "I cut'),("Koll's brother went with it.\"","Koll's brother went with it. His wages are still in here.\""))
flag('goose_in_court','field',0,'win','gc_little')
extra('goose_in_court','price','"A handful," says Geirstein quickly, because he has remembered what the two of you measured out in the field. "But a big handful."',flag='gc_little')
ed('the_first_wake','surf',('Hauk looks at the mallet in his hand.','Hauk reaches for his mallet.'))
ed('the_first_wake','board',("The builders gather round Hauk's board by the stew pot.","Hauk taps the drain plug back into the boat before he does anything else. Then the builders gather round his board by the stew pot."))
ed('the_first_wake','rope',('The line draws tight. Hauk stands inside a loose loop on the sand.','The line begins to run out. Hauk stands inside a loose loop on the sand.'))
ed('the_dry_seat','deck',('Use the empty tool chest as a seat','Empty the tool chest and turn it into a seat'))
y='six_red_beads'
ed(y,'string',('Hold the needle while Yrla feeds the thread','Set the needle upright so Yrla can drop beads over it'))
flag(y,'cloth',2,'win','six_bought')
alt(y,'girl',0,'win','six_bought','You ask what she ate before the cake you bought her. Yrla counts back to yesterday and stops. After a hot bowl of peas she threads a hair through a bead without missing. You show Haki her steady hands. He agrees to feed her before each lesson.')
alt(y,'girl',2,'win','six_bought','You tip the beads you paid for onto a flat stone and crush them. Yrla watches every one of them go. Then she gathers the red chips in the grey cloth. "He weighs the bits," she tells you. She can give back all the broken glass, and nobody will cut themselves on it. But she had hoped you would wear them.')
alt(y,'girl',3,'win','six_bought','You hold up the cloth you bought, high enough to hide the holes in the beads. A trader buys the lot for a necklace. You give Yrla a part of the silver, because she asks for it, and she runs. A customer leaves the market with glass that may cut the wearer.')
for p,d in D.items():
    d=json.loads(json.dumps(d).replace('"woman": "Eldrid"','"woman": "Eldbjorg"'))   # another Eldrid lives in Alder Bay
    json.dump(d,open(R+p+'.json','w'),ensure_ascii=False,indent=1);print(p+':',len(d['scenes']),'scenes')
