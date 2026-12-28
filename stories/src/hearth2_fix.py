"""hearth2_raw.json (from ChatGPT) -> hearth2.json: my corrections, kept here so that they can be made again."""
import json
R='/mnt/project-files/dnd-spill/design/scenes/'
h=json.load(open(R+'hearth2_raw.json'))
S={s['id']:s for s in h['scenes']}
S['ho_vemund']['title']='The Empty Seat'
S['ho_drum_silver']['needs']['not_flags'].append('ho_drifa_free')
for i in('ho_n_vigdis','ho_n_aslak'):
    for st in S[i]['steps'].values(): st['pic']='p1_1'
T=json.dumps(h,ensure_ascii=False)
for a,b in[ # ChatGPT's own check, report part 1 (28.12)
 ("If anybody is thinking of fetching the smith, he's gone to fetch me.","If anybody is going to fetch the smith, tell him to bring a ladder. And tell him I want a word with him about that pin."),
 ("She dyes wool. She came to draw water and the pin came out of the pole.","She dyes wool. The pin came out of the pole, and she ran out and grabbed the rope. I don't know what she was thinking."),
 ('"It was a present," says Grani. "From a man who charged me a great deal for it."',
  '"I carved it myself," says Grani. "You have no idea what a man ought to charge for work like that."'),
 ("Ask what he bought with Grani's money",
  'Ask what he needed the silver for'),
 ('"New shoes for my uncle. He was going',
  '"New shoes for my uncle. Grani paid me to sing at his father\'s funeral that same week. Uncle was going'),
 ('Ask him to sing what the other family heard',
  'Ask him to sing it once more, to the end'),
 ('She says the buckets were heavier going down."',
  'She says the empty buckets were heavier going down. I asked her how that could be. She says I should try carrying them before I argue about it."'),
 ("Grelod finds Rannveig's payment in the box. Vemund paid",
  "Grelod lays Rannveig's silver beside the wooden cup. Vemund paid"),
 ('Yusuf makes sure the big purse is empty. Drifa recognises her own little bag by the patch she sewed on the bottom. She opens it',
  'He turns the big purse upside down and shakes it until it is quite empty. In front of them lies a little leather bag. Drifa knows it by the patch she sewed on the bottom. She opens it'),
 ('"Please take it. My husband wants to learn to use it."',
  '"Please take it. My husband wants to learn to use it." On the way home you leave the axe outside the woodcutter\'s door. He has barred it from the inside.'),
 ('"He paid you twice to leave that bit out," she says through the door.\n\nAslak sits back on his heels. "I remember. It\'s about the time he sat on a snake." He wipes out both pictures.',
  '"He paid you twice to leave that bit out," she says through the door.\n\nAslak sits back on his heels. "I remember. It\'s about the time he sat on a snake. Then I don\'t owe him another song at all." He looks rather relieved, and wipes out both pictures.'),
 ('You can see your own worn heel sticking up through the middle.',
  'Your heel sticks up through a hole that has been worn right through the middle.'),
 ]:
    a,b=(json.dumps(x,ensure_ascii=False)[1:-1] for x in(a,b));assert T.count(a)==1,a;T=T.replace(a,b)
h=json.loads(T);S={s['id']:s for s in h['scenes']}
for i,k,c in(('ho_vigdis3','gate',2),('ho_aslak3','stairs',2)): # a no to love never changes the bond
    w=S[i]['steps'][k]['choices'][c]['win']['effects'];assert any(f.endswith('_friend') for f in w['flags']);del w['people']
S['ho_birches']['steps']['root']['choices'][0]['win']['effects']['gear_add']=['Fresh butter wrapped in leaves']
# a dice roll that fails must not send you to a place where you have been already
for i,k,c,f,t in(('ho_leeks','thing',1,'salt_cut','Half the people there begin arguing about which way the gate opens. Thorolf sends everyone back behind the stones. "You have seen the sea wall yourself," he tells you. "Next time, tell us what you saw there. Leave the bucket to Ubbe."'),
 ('ho_leeks','thing',2,'salt_cut','Thorolf calls for quiet. "You have seen the sea wall yourself," he says to you. "Next time, tell us what you saw there. Leave the shouting to the smith."'),
 ('ho_drum_silver','hole',1,'bone_clasp','"He\'s watching us now," she whispers. "But you have seen his purse, down at the landing. Think about the little fish on it. Did it have an eye of black horn, like this one? Tell me when he looks away."'),
 ('ho_drum_silver','hole',2,'bone_clasp','Grani keeps his purse shut. Drifa bends down to pick up a cup beside you. "You have seen the fish on his purse, down at the landing," she whispers. "Was its eye made of black horn, like this one? Think about it, and then we try again."')):
    w=S[i]['steps'][k]['choices'][c];assert w['lose']['next'] is None;w['lose']['effects']['alt']={'fact':f,'text':t}
def q(t,a,e,x,y,log): return {"title":t,"start":a,"end":e,"steps":[[a,x],[e,y]],"log":log}
h['quests']=[
 q("A Blessing from Rannveig","ho_vigdis_love","ho_with_vigdis","You love Vigdis. Find out what her mother once did with her wedding cloak, and then talk to her in the village.","Rannveig has said yes.","Rannveig gave you and Vigdis her blessing."),
 q("A Blessing from Vemund","ho_aslak_love","ho_with_aslak","You love Aslak. Find out why his uncle lost his seat at the jarl's table, and then talk to him in the hall.","Vemund has said yes.","Vemund gave you and Aslak his blessing.")]
json.dump(h,open(R+'hearth2.json','w'),ensure_ascii=False,indent=1)
