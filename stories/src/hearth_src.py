"""The calm main story: "A Hearth of Your Own". Writes hearth.json. Scenes with "at" are shown as things to do at that place in the town."""
import json
def o(t,n=None,**e): return {"text":t.strip(),"effects":e,"next":n}
def c(t,k,win,lose=None,roll=None,req=None): return {"t":t,"k":k,"req":req,"roll":({"stat":roll[0],"dc":roll[1]} if roll else None),"win":win,"lose":lose}
def b(i,n): return [{"id":i,"bond":n}]
def P(i,n,g,a,role,wish,flaw,pic,aka=None):
    d={"id":i,"name":n,"gender":g,"age":a,"being":"human","role":role,"wish":wish,"flaw":flaw,"pic":pic}
    if aka: d["aka"]=aka
    return d
berg=P("bergny","Bergny","woman",57,"Your aunt. Short on patience and never wrong about soup.","See you happy before she dies.","Says out loud what others only think.","a7_3",["your aunt=Bergny","Your aunt=Bergny"])
drifa=P("drifa","Drifa","woman",33,"Thrall and drummer in the hall. Hears everything.","Earn enough silver to buy her freedom.","Lies too fast.","a6_2")
odd=P("oddveig","Oddveig","woman",79,"The oldest woman in Alder Bay. Lost her only daughter.","Keep her granddaughter safe.","Never forgives anything quickly.","a7_2")
ylva=P("ylva","Ylva Stormhand","woman",28,"Builds ships with her father. Quick, proud and full of plans.","Sail to a coast nobody has named.","Would rather drown than ask for help.","a9_1")
torg=P("torgrim","Torgrim Oakhand","man",61,"Master shipbuilder and Ylva's father. Speaks little.","Never lose another child to the sea.","Hides fear behind anger.","a1_2")
rurik=P("rurik","Rurik Ashmane","man",34,"Shepherd with a raider's scars. A widower with a small daughter.","Give his daughter a quiet life.","Thinks he does not deserve a good one.","a4_1")
tora=P("tora","Tora","woman",6,"Rurik's daughter. Never stops asking questions.","Own a goat of her own.","Climbs everything.","a8_4")
part={"id":"partner"}
def S(id,title,label,k,at,steps,cast,start=None,pic=None,who=None,**x):
    n={"flags":[],"not_flags":[],"state":[],"min_age":18}; rep=x.pop("repeat",False); adult=x.pop("adult",False); time=x.pop("time",[])
    ex={q:x.pop(q) for q in("start_by","cost") if q in x}
    n.update(x)
    if not rep: n["not_flags"]=n["not_flags"]+[id+"_done"]
    d={"id":id,"title":title,"label":label,"k":k,"at":at,"who":who,"repeat":rep,"adult":adult,"where":["village"],"season":[],"time":time,"needs":n,"cast":cast,"start":start or next(iter(steps)),"steps":steps,**ex}
    for s in steps.values():
        if pic: s.setdefault("pic",pic)
        if not rep:
            for h in s["choices"]:
                for r in(h["win"],h["lose"]):
                    if r and r["next"] is None and not r["effects"].pop("again",0): r["effects"].setdefault("flags",[]).append(id+"_done")
    return d
def st(t,*ch,**x): return {"text":t.strip(),"choices":list(ch),**x}
A=[]
# ---------------------------------------------------------------- the beginning
A.append(S("ho_start","The Empty Chairs",None,"talk",None,{
"goat":st("""It is the first warm morning of spring in Alder Bay. You live on a small farm with your aunt Bergny. She raised you, she feeds you, and this morning she is angry with you.

"Look at this table," she says. "Eight chairs. When I was young, every one of them was full. Now it is you, me, and six places for dust." She puts a bowl of porridge in front of you, hard enough to make it jump. "I am fifty-seven. I would like to hear somebody laugh in this house before I am dead."

Before you can answer, something walks across the roof. The roof is made of turf, with grass growing on it, and the neighbour's goat has climbed up to eat. You both look up. There is a long, slow, tearing sound.

Then a hoof comes through the ceiling, right above your aunt's head.""",
 c("Pull your aunt away from the table","do",o("""You grab her by the apron and pull. A moment later the goat comes down through the roof together with half a cartload of earth, and lands on the table with all four legs out. It looks at you. Then it eats your porridge.

Bergny stands with her back against the wall and earth in her hair. She starts to laugh. She laughs until she has to hold on to you. "Well," she says at last, and wipes her eyes. "Seven chairs. The goat broke one." """,'talk',people=b("bergny",10),xp=15),
 o("""You grab her by the apron, but the apron comes off and Bergny does not. The goat falls through the roof with half a cartload of earth, bounces off the table and knocks you flat on the floor.

When the dust settles, your aunt is standing exactly where she stood before, without a mark on her. The goat is sitting on your chest. "Good," says Bergny. "Now there are three of us." She helps you up and feels your ribs with hard, careful fingers.""",'talk',hp=-1,people=b("bergny",8)),("DEX",12)),
 c("Climb up and get the goat down before it falls","adv",o("""You run outside and climb the wall. The goat is standing with one leg through the roof, and it is too proud to look worried. You talk to it, lift the leg free and carry it down over your shoulder while it chews on your hair.

Half the village has stopped to watch. A woman with a carpenter's axe in her belt claps her hands. A big man with a sheep under his arm nods at you, very seriously, like one worker to another. You go back in with burning ears. There is a hole in the roof, but the house is still a house.""",'talk',xp=20,silver=1),
 o("""You run outside and climb up. The goat sees you coming, jumps, and lands safely on the grass. You do not. You go straight through the hole it made, and land on the table, in the porridge.

Your aunt looks down at you for a while. "I asked for more people at the table," she says. "This is not what I meant." """,'talk',hp=-1,people=b("bergny",5)),("STR",12)),
 c("Ask your aunt what she really wants from you","talk",o("""You move your bowl a little to the left and ask her, while earth begins to fall between you. Bergny does not look up. "I want to know that somebody sits here with you when I am gone," she says quietly. "That is all. I am tired of being angry about it, but I do not know how else to say it."

Then the goat comes down. It takes the table, two bowls and most of the good moment with it. But your aunt has taken your hand, and she does not let go until the dust has settled.""",'talk',people=b("bergny",15)))),
"talk":st("""You carry the goat home, sweep the floor and stretch an old sail over the hole. One of the eight chairs lies in pieces beside the woodshed, so now there are seven. By midday the two of you are sitting on the doorstep in the sun, eating what is left of the bread.

"I will say this once," says Bergny. "I am not going to choose anybody for you. My father chose for me, and that man snored for nineteen years." She points down at the village with her knife. "But go out. Talk to people. Work, so that you have some silver. There is Ylva down in the boatyard, who shouts at her own father. There is Rurik up on the hill, who talks only to sheep. In the evening there are always strangers in the hall. And if you want no husband or wife at all, bring home a friend. Bring home a child who needs a bed. Just bring somebody."

She cuts the last piece of bread in two, and gives you the bigger half.

"And remember one thing. In this village you do not only marry a person. You marry the old ones around them too. Ask people about them before you knock on the door.\"""",
 c("Promise to fill the chairs","talk",o("""You promise. Bergny nods, as if you had promised to fetch water. But a little later you hear her inside the house, singing while she washes the bowls. She has not sung since the winter you were ill.

You walk to the gate. From here you can see all of Alder Bay: the boatyard, the hall, the pasture and the dark edge of the forest. You can go wherever you like.""",people=b("bergny",10),xp=10)),
 c("Say that you will do it in your own time","talk",o(""""Of course you will," says Bergny. "You were three weeks late when you were born, too." She stands up slowly, with one hand on your shoulder. "Take the time you need. But take it outside. I have a floor to dry."

She shuts the door behind you, and you are standing at the gate with bread in your hand. All of Alder Bay lies below you: the boatyard, the hall, the pasture and the dark edge of the forest.""",people=b("bergny",5),xp=10)),
 c("Ask what she knows about Ylva's father and Rurik's family","exp",o("""Your aunt gives you a pleased smile. "Now you are thinking," she says. "Ylva's father, Torgrim, hates it when people praise his ships. He says that a person who praises a ship they have not looked under is a fool or a thief. Ask him something real instead."

"And Rurik was married to old Oddveig's daughter. She died four winters ago. Nobody gets near that man or his little girl without passing Oddveig first. But what she wants to hear, I do not know. Ask somebody with sharper ears than mine. Ask Drifa in the hall." """,facts=["torgrim_praise"],people=b("bergny",5),xp=10))),
},[berg],pic="p1_1"))
# ---------------------------------------------------------------- facts, by asking
A.append(S("ho_drifa","What Drifa Hears","Talk to Drifa while she washes cups","talk","hall",{
"cups":st("""The hall is almost empty in the daytime. Drifa is on her knees beside a tub of water with more than forty dirty cups. She is a thrall, which means that she belongs to the hall and works without pay. But she also plays the drum on feast nights, and people give her small pieces of silver for it. When she has enough, she will buy her freedom.

"Sit down," she says. "If you stand there, somebody will think I am talking. If you wash, we are working." She throws you a wet cloth.

For a while you wash cups together. Then she looks at you from the side. "I pour the beer in here every night," she says. "People think that a thrall has no ears. So I know who owes silver, who loves whom, and who cried behind the woodshed on Thursday." She holds up a cup against the light. "You have a question in your face. You get one answer for free. I am in a good mood.\"""",
 c("Ask what old Oddveig wants to hear","talk",o("""Drifa stops washing. "Not what you think," she says. "Everybody comes to Oddveig and says how sorry they are about her daughter. She hates it. They all say that she is dead. Nobody says what she was like."

She looks towards the door before she goes on. "Her name was Signy. She was terribly loud. She laughed so much at her own wedding that she fell off the bench. If you go to Oddveig, ask her about that. Ask her to tell you about the laughing." """,facts=["oddveig_signy"],people=b("drifa",8),xp=15)),
 c("Ask why Torgrim never lets Ylva sail","talk",o(""""He had a son too," says Drifa in a low voice. "Eirik. He was nineteen. He took out a boat that was not finished, because he wanted to show his father that he could. They found the boat."

She puts the cup down very carefully. "Torgrim built that boat. He has never said one word about it, but every autumn, on the same day, he is drunk in that corner, and I am the one who puts a blanket over him. If you want to talk to Torgrim about his daughter, you must know that you are also talking about his son." """,facts=["torgrim_son"],people=b("drifa",8),xp=15)),
 c("Ask her nothing, and wash the cups with her","do",o("""You say that you have no question, and you go on washing. Drifa looks at you for a long time. "Nobody has ever done that," she says.

When the last cup is dry, she dries her hands and speaks quickly, as if it was a present she was not used to giving. "Oddveig is tired of people who are sorry. Ask her about her daughter's laugh. Her name was Signy. And Torgrim lost a son in one of his own boats. His name was Eirik. Be kind to them both." Then she pushes you out of the door before you can thank her.""",facts=["oddveig_signy","torgrim_son"],people=b("drifa",20),xp=20),
 o("""You say that you have no question, and you wash cups until your fingers are white. Then you drop one, and it breaks. Both of you stand still and listen. Heavy steps come closer. "That was me," says Drifa quickly to the steward who looks in. "My hands were wet."

When he has gone, she lets out her breath. "Now you owe me," she whispers. "But since you wanted to be kind: Torgrim lost a son in one of his own boats. Eirik. Remember the name." """,facts=["torgrim_son"],people=b("drifa",10),silver=-1),("WIS",12))),
},[drifa],pic="p2_1",who="drifa",flags=["ho_start_done"]))
# ---------------------------------------------------------------- Ylva
A.append(S("ho_ylva1","The Ship That Would Not Wait","See what all the shouting at the boatyard is about","adv","harbour",{
"launch":st("""Half the village stands on the beach below the boatyard. Today Torgrim Oakhand is putting a new ship on the water. It is a big, beautiful trading ship, and it lies high up on the beach on a row of round logs. Twenty men hold it back with ropes. When Torgrim gives the sign, they will let it roll slowly down into the sea.

"Wait!" somebody shouts. A young woman with an axe in her belt and tar on her cheek is lying on her stomach under the ship. This is Ylva, Torgrim's daughter. "The third log is cracked! Father, stop them!"

"I looked at the logs this morning," says Torgrim.

"Then look again!"

There is a loud crack. The third log breaks in two. The ship jerks forward, and one after another the ropes are pulled out of the men's hands. The whole ship begins to roll towards the water, faster and faster. And Ylva is still under it. Her sleeve is caught on a nail in the hull, and it is dragging her along.""",
 c("Throw yourself down and cut her sleeve loose","do",o("""You run beside the ship, throw yourself flat and get your knife into the cloth. One cut, two, and she is free. You roll away together, over and over, while the hull thunders past so close that you feel the wind from it. Then the ship hits the water and throws a wave over the whole village.

You are lying in the wet sand with Ylva half on top of you. She has one sleeve, a bloody elbow and very wide eyes. "I said that the log was cracked," she says. Then she starts to shake, and holds on to your shirt until it stops.""","after",people=b("ylva",18),xp=25),
 o("""You run beside the ship, throw yourself flat and catch her arm. The cloth does not give way, so now the ship is dragging both of you. Stones scrape your back. Then Ylva gets her axe out and cuts off her own sleeve, a finger's width from your nose, and you roll away together while the hull thunders past.

The ship hits the water and throws a wave over the whole village. "You were in the way," says Ylva, breathing hard. Then she sees your back, and her face changes. "You came in under it," she says. "Are you mad?" """,'after',hp=-3,people=b("ylva",15)),("DEX",12)),
 c("Push a log across the path of the ship","do",o("""You put your shoulder to the biggest log on the beach and push it in front of the ship. The hull hits it with a noise like thunder, slides sideways, and slows down for the space of one breath. That is enough. Ylva tears herself loose and rolls out between your feet.

The ship slides past and into the water. It floats, a little crooked, with a long white scratch on its side. Torgrim looks at the scratch. Then he looks at his daughter, who is alive, and he has to sit down on a barrel.""","after",people=b("ylva",14)+b("torgrim",8),flags=["ho_scratch"],xp=25),
 o("""You put your shoulder to the biggest log on the beach. It is heavier than it looks. When it finally rolls, it rolls over your foot. But the men have seen what you are trying to do. Five of them throw themselves at the log together with you, and it lands in front of the ship.

The hull hits it and slows down, just long enough. Ylva comes crawling out with sand in her mouth. She sees you hopping on one leg and points at you. "That one," she says to the others. "That one was thinking." """,'after',hp=-2,people=b("ylva",12)),("STR",12)),
 c("Shout to the men to pull on one side only","talk",o(""""Left side!" you roar. "Everybody on the left rope!" There is something in your voice that makes twenty frightened men obey. They throw themselves at one rope. The ship swings, digs its keel into the sand, and stops with a groan, half in the water and leaning like a drunk man.

It is very quiet. Then a hand with tar on it comes out from under the hull. "Whoever shouted that," says Ylva's voice, "please help me out. And please do not tell my father that he was wrong. I want to do it myself." """,'after',people=b("ylva",16),xp=25,renown=1),
 o(""""Left side!" you roar. Half of the men pull to the left, and the other half pull to their own left, which is the other side. The ship swings back and forth like an angry cow. It does not stop, but it swings enough for the nail to let go. Ylva is thrown out on the sand and slides all the way to your feet.

She looks up at you. "That was the worst order I have ever heard," she says. "Thank you." """,'after',people=b("ylva",10)),("CHA",12))),
"after":st("""The ship is tied up, and people go home to talk about it. You are sitting on an upturned boat while Ylva puts a wet cloth on everything that hurts. Some of it is yours and some of it is hers.

Her father comes over. Torgrim is a big, grey man with hands like oak roots. He stops in front of his daughter, opens his mouth, and closes it again. "You shall not work under a hull again," he says at last.

"I am a shipbuilder, Father. That is where the ship is."

"You shall not," he says, much louder than he needs to, and walks away. Ylva throws the cloth into the bucket so that the water splashes. "I am a grown woman!" she shouts after him. He does not turn around.

She sits down beside you. She is still angry, but her hands are shaking a little. "Everybody saw that," she says. "Tomorrow they will say that I am a child who plays with boats." She looks at you. "What did you see?\"""",
 c("Say: \"I saw the only one who had looked at the log\"","talk",o("""She says nothing for a moment. Then she smiles, slowly, and it changes her whole face. "Say that again tomorrow," she says. "Loudly. In the hall."

When you get up to go, she puts something in your hand. It is a nail made of iron, bent and still warm from her fist. It is the one that caught her sleeve. "Keep it," she says. "So that you remember to come back and tell me what else you see." """,people=b("ylva",14),flags=["ho_ylva_nail"],xp=10)),
 c("Say: \"I saw a father who was very frightened\"","talk",o("""Ylva looks down the beach, where her father is standing alone with his hand on the ship. "He is never frightened," she says. But she says it slowly.

After a while she leans her shoulder against yours. "Nobody else would have said that to me today," she says. "They would have said that I was right, or that I was stupid." She stays there until the cloth has dried. "Come back," she says. "I think better when you are sitting here." """,people=b("ylva",12)+b("torgrim",5),xp=15)),
 c("Make her laugh by copying her father's walk","do",o("""You get up, pull your shoulders to your ears, and stamp along the beach with your arms out like two oars. "You shall not!" you growl at a seagull. Ylva laughs so hard that she slides off the boat.

Then you see that Torgrim has turned around. He is looking straight at you. For a terrible moment nobody breathes. The corner of his mouth moves. "The left foot," he says. "I drag it more." And he goes in and shuts the door.""",people=b("ylva",14)+b("torgrim",10),xp=15),
 o("""You get up, pull your shoulders to your ears and stamp along the beach. Ylva is not looking at you. She is looking at something behind you. You turn around. Torgrim is standing there with a hammer in his hand.

"Go on," he says. You do not go on. He walks past you without another word. Behind you, Ylva is holding both hands over her mouth, and tears are running down her cheeks. "Oh, you poor thing," she says when she can speak. "You have to come back tomorrow. I must know if you live." """,people=b("ylva",12)+b("torgrim",-6)),("CHA",12))),
},[ylva,torg],pic="p4_3",who="ylva",flags=["ho_start_done"],time=["morning","midday"]))
A.append(S("ho_ylva2","What She Builds at Night","Ylva is waving to you from behind the boathouse","adv","harbour",{
"ship":st("""The sun has almost gone down. Ylva pulls you in behind the boathouse and holds a finger to her lips. "Can you keep a secret?" she whispers. "Say yes, or go home."

You say yes. She leads you along the shore, under some low branches and into a small cave where the sea comes in. She lights a lamp.

There is a ship in there. It is not big, perhaps the length of six men, but you have never seen one like it. It is slim and light, and every plank fits so well that you cannot get a fingernail between them. "I have built on her for three years," says Ylva. "Every night, when Father sleeps. She is not made for carrying dried fish along the coast. She is made to go out there." She points at the dark opening, where the open sea begins.

Then she bites her lip. "I have never dared to try her. You need two people. And if Father finds out, he will burn her." Outside, a grey wall of fog is slowly coming in from the sea. She has not seen it yet.""",
 c("Say yes, and warn her about the fog","exp",o("""You point at the fog. Ylva swears, softly and for a long time. Then she thinks. "One trip around the seal rock," she says. "If we keep the sound of the waves on our left side all the time, we can find the way home without seeing anything."

You push the ship out together. She slides into the water without a sound, like something that has been waiting for it. Ylva has both hands on the steering oar. She is crying and laughing at the same time, and does not seem to know about either.""","fog",people=b("ylva",14),flags=["ho_fog_ready"],xp=20),
 o("""You point at the fog, but you think that it is much further away than it is. "We have time," you say. "Now or never!" says Ylva. You push the ship out and jump on board. The ship slides into the water without a sound, like something that has been waiting for it.

Ylva has both hands on the steering oar. She is laughing out loud. You are laughing too, right until you look back and see that the land is gone. Everything is grey.""","fog",people=b("ylva",12)),("PER",12)),
 c("Take an oar and jump on board at once","adv",o("""You do not ask anything. You take an oar, throw it on board and jump after it. Ylva stares at you. "Just like that?" she says. "Just like that," you say.

The ship slides into the water without a sound, and with every pull of the oars it goes faster than any boat you have ever sat in. Ylva screams with joy. The scream comes back to you from all sides, soft and strange. Then you both notice that you cannot see the land any more. Everything is grey.""","fog",people=b("ylva",18),xp=10)),
 c("Ask her why her father would burn it","talk",o("""Ylva puts her hand on the ship as if it was a horse. "Because of my brother," she says. "Eirik went out in a boat that was not finished. I was seventeen. I helped him push it out." She has clearly never said that last part to anybody. "Father thinks that he built it badly. He did not. We took it before he was done."

She wipes her nose with her sleeve. "This one is done," she says. "Will you come?" You push the ship out together, and neither of you looks at the sky. When you have rounded the first rock, everything is grey.""","fog",people=b("ylva",20),facts=["torgrim_son","ylva_secret"],xp=15))),
"fog":st("""The fog is so thick that you can hardly see Ylva at the other end of the ship. There is no wind. The water drips from the sail. Somewhere close by, waves are breaking on rocks, but the sound seems to come from every side.

"Do not row," she whispers. "Listen." You both listen. Something scrapes along the bottom of the ship, slowly, from one end to the other. It is only a rock, but Ylva has turned quite white. "This was how it was," she says. "That night. He called to me from out there, and I called back, and then he did not call any more."

She is holding the steering oar so hard that her fingers have locked. The ship is turning around by itself. If nobody does anything, the sea will put you on the rocks. She looks at you, and for the first time since you met her, she does not have a plan.""",
 c("Follow the sound of the waves home, as you agreed","adv",o("""You remind her of the plan, quite calmly, as if you were talking about bread. Waves on the left side. You row, she steers. You count the strokes out loud, and after a while she is counting too.

Then the bottom scrapes softly against sand, and you are standing in the cave again with water in your shoes. Ylva does not let go of the oar at once. When she does, she takes your face in both hands and puts her forehead against yours. "We came back," she says. "She came back. We came back." """,people=b("ylva",22),flags=["ho_ylva_sailed"],xp=30),req={"flags":["ho_fog_ready"]}),
 c("Sing, so that you can hear the echo from the cliffs","talk",o("""You start to sing the only song you can remember, which is about a cow. You sing it in every direction. On one side the sound just disappears. On the other side the cow comes back to you, faint and hollow. That is the cliff. That is home.

Ylva begins to laugh, and then she sings with you, loud and terribly out of tune. When you glide into the cave, you have reached the ninth verse. "If I ever get lost out there," she says quietly, "it has to be with you." Then she turns as red as the lamp.""",people=b("ylva",24),flags=["ho_ylva_sailed"],xp=30),
 o("""You start to sing. The fog eats every sound. But somewhere, far to the right, a deep and very angry voice answers. "WHO IS THAT?" It is Torgrim. He is standing on the point with a torch, and you can see it as a small yellow spot.

You row towards the light and find the cave just in time, before he comes down to the beach. You lie flat on the bottom of the ship, side by side, without breathing, while his steps go past outside. Ylva has taken your hand. When the steps are gone, she forgets to let go of it.""",people=b("ylva",20)+b("torgrim",-3),flags=["ho_ylva_sailed"],xp=20),("CHA",12)),
 c("Take the oar out of her hands and hold them until they are warm","do",o("""The ship can wait for ten breaths. You climb over to her, loosen her fingers from the oar, one at a time, and hold them between your own. "He called you because he was glad that you were there," you say. She puts her head against your neck and cries for her brother. She has never dared to do that where somebody could see it.

A little wind comes up while you are sitting there. The fog opens like a curtain, and the moon shines on the water all the way home. Ylva wipes her face and takes the oar again. "Hold on," she says, in her own voice. "Now I shall show you how fast she can go." """,people=b("ylva",26),flags=["ho_ylva_sailed","ho_ylva_eirik"],xp=25),
 o("""You climb over to her and hold her hands. You have just begun to say something wise when the ship hits a rock. Both of you fall over. Water comes in through a small crack, and suddenly nobody has time to be sad.

You empty the ship with your shoes while Ylva steers, swears and gives orders, and the more she swears, the more she becomes herself. You reach the cave with water up to your knees. "One crack!" she says happily. "Only one! Did you see how she took it?" Then she kisses you on the cheek, and it surprises her more than it surprises you.""",people=b("ylva",22),hp=-1,flags=["ho_ylva_sailed"],xp=15),("WIS",12))),
},[ylva,torg],pic="p4_3",who="ylva",flags=["ho_ylva1_done"],time=["evening"],bond={"ylva":15}))
A[-1]["steps"]["fog"]["pic"]="p4_1"
A.append(S("ho_ylva3","The Merchant's Gold Arm Ring","Ylva is sitting alone on the pier. Go to her","talk","harbour",{
"ring":st("""Ylva is sitting at the end of the pier with her feet in the water. She does not turn around when you come. Next to her lies an arm ring of real gold. It is worth more than your aunt's farm.

"His name is Sigvat," she says. "He owns eleven ships. He came this morning, looked at our work, looked at my teeth, and asked Father what he wanted for me." She pushes the ring with one finger, as if it was a dead fish. "Father has not said yes. But he has not said no either. He says that Sigvat's ships stay close to the shore, and that I would be safe there."

She picks up the ring and weighs it in her hand. "I would have a big house and a seat by the fire, and never tar on my face again. I have until sunrise to answer." Now she looks at you. Her eyes are red, but her voice is steady.

"I am not going to ask you to save me. I can say no by myself. I only want to know one thing before I do it. Is there a reason to stay in Alder Bay that is not a ship?\"""",
 c("Say: \"Yes. Me.\"","talk",o("""It is only two words, but they seem to use up all the air on the pier. Ylva looks at you with her mouth a little open. Then she stands up, takes the gold ring, and throws it as far as she can.

It flashes once in the sunlight and falls into the sea. "Oh no," she says. "That was worth forty cows." Then she begins to laugh, and she is still laughing when she takes hold of your shirt with both hands and kisses you. She tastes of salt and tar. Somewhere behind you, a merchant is shouting.""","kiss",romance="ylva",people=b("ylva",20),flags=["ho_ylva_love"],xp=20)),
 c("Kiss her instead of answering","do",o("""You bend down. You do it slowly, so that she has time to turn away. She does not turn away. She meets you halfway, so quickly that your noses bump together, and both of you say "sorry" at the same time.

The second kiss goes much better. When you finally look up, the gold ring has fallen into the water between the planks. Neither of you saw it happen. "He is going to want that back," says Ylva. She does not sound as if she cares.""","kiss",romance="ylva",people=b("ylva",22),flags=["ho_ylva_love"],xp=20)),
 c("Say that you are her friend, and that she should follow her own heart","talk",o("""Ylva nods slowly. For a moment she looks sad. Then she takes a deep breath, like somebody who has put down something heavy. "Thank you for not lying," she says. "Then I know that I am staying for the ship. That is a good reason too."

She walks up the beach with a straight back and gives the ring back to the merchant herself. You can hear her voice all the way out here. When she comes back, she sits down beside you again, and you share a piece of dried fish and watch his ship sail away.""",flags=["ho_ylva_friend"],xp=20))),
"kiss":st("""It has become dark. The merchant has sailed, after a lot of shouting. You and Ylva are sitting in her ship in the cave, under a woollen blanket, with the lamp between you. The water knocks softly on the hull.

"I have thought about this," she says. "About you. I have thought about it while I should have been measuring planks. There is one that is a whole hand too short, and that is your fault." She shows you with her fingers how short it is.

Then she becomes serious. "I do not play with this," she says. "If you want to go home now, we are still friends tomorrow. If you want to stay, I want that too. And if this is for real, then one of us must talk to my father. He will not make it easy." She leans closer. You can feel how warm she is. "What do you want?\"""",
 c("Stay with her tonight","talk",o(""""I want to stay," you say. "Good," says Ylva, and blows out the lamp. Then she hits her head on the mast, and you both laugh until the ship rocks.

You wake up because a seal is looking at you over the edge of the ship. The morning light comes in from the sea. Ylva is asleep with her head on your arm and tar on her nose. You lie still for as long as you can, until your arm has gone completely dead.""",intimacy="ylva",people=b("ylva",18),xp=15),req={"flags":["ho_ylva_love"]}),
 c("Kiss her good night, and say that you will speak to Torgrim","talk",o(""""You?" says Ylva. "To Father? Alone?" She looks at you as if you had offered to wrestle a bear. Then she takes a leather string from her neck, with a small ship on it, carved out of whalebone. She hangs it around your neck.

"Then you need this more than me," she says. "Find out what he cares about before you go to him. Do not go there with sweet words." She walks with you all the way to your aunt's gate, and then you have to walk her home, and then she walks you home again.""",people=b("ylva",16),gear_add=["A small ship of whalebone, from Ylva"],xp=15)),
 c("Tell her that you want this, but slowly","talk",o("""She lets out a long breath. "Good," she says. "I am much faster with an axe than with this." She lifts the blanket, and you sit close together without doing anything except listening to the water.

She tells you about the coast she wants to find. You tell her about the goat on the roof. When the lamp goes out by itself, she has fallen asleep on your shoulder in the middle of a word.""",people=b("ylva",20),xp=15))),
},[ylva,torg],pic="p3_2",who="ylva",flags=["ho_ylva2_done"],not_flags=["ho_engaged","ho_married"],time=["midday","evening"],bond={"ylva":35},adult=True))
A[-1]["steps"]["kiss"].update(pic="p4_3",day=False)
A.append(S("ho_torgrim","The Man with the Axe","Ask Torgrim if you may marry Ylva","talk","harbour",{
"door":st("""Torgrim Oakhand is alone in the boathouse. He is cutting a plank with a broad axe, and he does not stop when you come in. Chips of wood fly around your ears. On the wall behind him hang all his tools in a straight line. There is one empty hook.

"I know why you are here," he says. "The whole village knows why you are here. The gulls know it." The axe falls. "You want my daughter."

By law, Ylva's family must agree if a marriage is to count, so that both families are bound to help each other. But everybody knows that this is not about the law. Torgrim puts down the axe, and now it is worse, because now he is looking at you.

"A merchant with eleven ships stood where you are standing," he says. "I did not say yes to him. So tell me. What do you have to say that is worth more than eleven ships?\"""",
 c("Say Eirik's name, and ask him to tell you about his son","talk",o("""It becomes so quiet that you can hear the sea under the floor. Torgrim turns to the empty hook on the wall. He stands like that for a long time. "That was his axe," he says at last. "Nobody has said his name to me since the day we lost him. They think it is kind."

Then he talks. He tells you about a boy who could not sit still, who fell into the tar barrel twice. He laughs once, and it seems to surprise him. In the end he wipes his face with his big hand. "I cannot keep her on land," he says. "I know that. I have always known. But if she sails, she shall sail with somebody who asks before setting out." He holds out his hand. "Yes," he says. "You have my yes." ""","yes",people=b("torgrim",30),flags=["ho_engaged","ho_with_ylva"],xp=30),req={"facts":["torgrim_son"]}),
 c("Do not praise anything. Ask why the plank is cut against the grain","exp",o("""Torgrim raises one eyebrow. "You see that?" he says. He holds the plank up to the light and shows you how the wood twists by itself, and how a crooked plank in the right place is stronger than a straight one. He forgets that he is angry. He forgets to be short, too.

When he has talked himself warm, he stops and looks at you. "Eleven ships," he says, "and that man never asked one question." He gives you the axe, with the handle first. "Finish the plank. If it holds, you may have my yes. If it does not hold, you may try again." You cut for two hours. It holds.""","yes",people=b("torgrim",22),flags=["ho_engaged","ho_with_ylva"],xp=30),req={"facts":["torgrim_praise"]}),
 c("Speak straight from the heart","talk",o("""You have no plan. You say that you own half a farm, a hole in the roof and very little silver. You say that Ylva makes you want to get up in the morning. You say that you will never ask her to be smaller than she is.

Torgrim stands still for a very long time. "I had a speech ready," he says. "I was going to say no." He scratches his beard. "It was a good speech, too." Then he sighs, all the way from his boots. "Yes," he says. "All right. Yes. But you mend that roof first." ""","yes",people=b("torgrim",15),flags=["ho_engaged","ho_with_ylva"],xp=35),
 o("""You begin by saying how beautiful his ships are. It is the wrong beginning. "Which one?" says Torgrim. "Have you looked under it? Do you know what holds it together?" You do not. After that, every word comes out crooked.

"Come back when you know something about me, or about ships," he says and picks up the axe again. "Until then you are only somebody who wants something." The next chip of wood hits you on the forehead. He has not said never. But you ought to ask some people about him before you try again.""",None,again=1,people=b("torgrim",-3),hp=-1),("CHA",16)),
 ),
"yes":st("""There is a crash behind the door. Ylva falls into the room together with a bucket. She has been listening. "He said yes!" she says from the floor. "Father, you said yes!"

"I know what I said," says Torgrim.

She throws herself around his neck, and then around yours, and then she stops. She looks at her father, and you can see that she has decided something. "There is one more thing," she says. "I have a ship. In the cave. I have built her at night for three years."

Torgrim says nothing. A vein is beating in his forehead. "The ship in the cave," he says slowly. "The one with the planks you thought I did not miss. The one I have looked at every single morning for three years, while you slept." Ylva opens her mouth, but no sound comes out. "The keel is good," says her father. "The mast is too short.\"""",
 c("Ask him to help her finish the ship","talk",o(""""Me?" says Torgrim. He looks at the empty hook on the wall. Then he takes down the axe beside it and hangs it in the empty place, where his son's axe used to be. "We will start with the mast," he says to Ylva. "At sunrise. And you shall be there too," he says to you, "because somebody must carry it."

Ylva takes his hand and yours and holds on to both. She is crying, and so is Torgrim, but he says it is the tar.""",people=b("ylva",20)+b("torgrim",20),flags=["ho_ship_blessed"],xp=20)),
 c("Laugh. You cannot stop yourself","do",o("""It begins as a small sound in your nose. Ylva looks at you with murder in her eyes. Then her mouth begins to shake too. In the end you are both sitting on the floor, howling with laughter, while Torgrim stands above you with his arms crossed.

"Three years," he says. "She put branches in front of it. Branches from a tree that does not grow here." That is too much even for him. The people out on the pier will talk for years about the day Torgrim Oakhand was heard laughing.""",people=b("ylva",22)+b("torgrim",15),xp=20)),
 c("Set the day for the wedding at once, before anybody changes their mind","talk",o(""""At the next feast," you say quickly. "In the hall. With everybody." "With everybody," says Ylva. "With beer," says Torgrim, and that is his whole contribution to the plan.

By evening the news has gone around the village twice. Your aunt has started to brew. She stops you at the gate, says nothing at all, and hugs you so hard that something in your back goes click.""",people=b("ylva",15)+b("bergny",20),xp=20))),
},[torg,ylva],pic="p3_3",who="torgrim",flags=["ho_ylva_love"],not_flags=["ho_engaged","ho_married"],time=["morning","midday"]))
A.append(S("ho_visit_ylva","A While with Ylva","Spend some time with Ylva","talk","harbour",{
"v1":st("""Ylva is boiling tar in a big pot, and it smells terrible. "Good, you came," she says. "Stir this, and do not breathe through your nose." She has black fingerprints all over her face, and nobody has told her.

"Tell me something," she says while you stir. "Something that nobody else in this village knows. I am tired of talking about the weather and the price of nails.\"""",
 c("Tell her something true about yourself","talk",o("""You tell her. It is only a small thing, but you have never said it out loud. Ylva does not laugh. She thinks about it while the tar bubbles.

"I am glad you told me," she says. Then she lifts her hand to push the hair out of your eyes, and leaves a big black stripe across your forehead. You wear it all the way home.""",people=b("ylva",10),xp=5)),
 c("Tell her that she has tar on her nose","talk",o(""""Where?" she says, and rubs it, and now she has tar on both cheeks as well. "Better?" "Much better," you say. She looks into the water barrel, sees herself and screams.

Then she comes after you with the tar brush. You are quick, but she knows the boatyard better than you do.""",people=b("ylva",9),xp=5))),
"v2":st("""Ylva is holding one end of a long plank and looks around for somebody to hold the other. "You!" she says when she sees you. "Lift. No, higher. No, your other higher."

It takes a long time to fit a plank to a ship. You have to stand very close together, and neither of you can move. "So," says Ylva after a while, with her cheek almost against yours. "Do you come here often?\"""",
 c("Hold the plank steady until she is done","do",o("""You stand like a post while she hammers in one nail after another. Your arms are burning. When the last nail is in, the plank sits as if it had grown there.

"Father drops it after ten nails," she says. "You held it for thirty." She squeezes your sore arm, a little longer than she has to.""",people=b("ylva",10),xp=8),
 o("""You last for twenty nails. Then your arms give up, the plank slides down, and you both end up sitting on the sand with it across your knees like a very long table.

"Shall we eat?" says Ylva, and takes some bread out of her bag. So you do.""",people=b("ylva",8)),("CON",12)),
 c("Ask her about the coast she wants to find","exp",o("""She forgets the hammer. She tells you about a trader who was blown off course and saw a green land far in the west, with no smoke from any house. "Think of it," she says. "Trees that nobody has cut. Beaches without names."

She looks out over the sea, and you look at her. The plank gets heavier and heavier. You do not say a word about it.""",people=b("ylva",10),xp=5)))
},[ylva],start=["v1","v2"],pic="p4_3",who="ylva",flags=["ho_ylva1_done"],not_flags=["ho_married"],time=["midday"],repeat=True))
# ---------------------------------------------------------------- Rurik
A.append(S("ho_rurik1","The Girl in the Bog","Somebody is calling for help in the hills","adv","pasture",{
"bog":st("""You are walking up to the sheep pasture when you hear a small voice, high and angry. "I am NOT stuck!" it shouts. "I am only standing here!"

You run up over the hill. Below you lies a green, wet bog, the kind that looks like a meadow until you step on it. In the middle of it stands a little girl, about six years old. The mud reaches up to her chest. She is holding a lamb above her head with both arms. The lamb is screaming. The girl is not.

A big man comes running down the other side of the hill, faster than you would have thought possible. It is Rurik Ashmane, the shepherd. People in the village say that he was a raider once, and that he has killed more men than he has sheep. "Tora!" he roars. "Do not move!"

"I CAN'T move, Papa," says the girl, very patiently. Then she sinks a little deeper, and the mud reaches her chin. Rurik throws himself straight out into the bog, and sinks to his waist at once. He is too heavy. He stretches out his hand, but it is much too far.""",
 c("Lie down flat and crawl out to the girl","do",o("""You lie down on your stomach and slide forward like a seal, so that the bog can carry you. It is cold, and it smells of rotten eggs. "Hello," says the girl when you get there. "Take the lamb first. She is scared."

You push the lamb back over the mud, and then you get your arms around the child and pull. The bog lets her go with a long, rude sound. Tora thinks about it. "That was the bog," she says. "Not me." When you crawl back up on dry land, she is hanging around your neck, laughing.""","dry",people=b("rurik",16)+b("tora",20),xp=25),
 o("""You lie down and crawl, but halfway out one arm goes through, and then your whole face. When you come up again, you cannot see. "To the left!" calls the girl. "More left! You look like a troll!"

Your hand finds hers. You pull, and she pulls, and the lamb kicks you in the ear. In the end you are lying on dry land, all three of you, brown from head to foot. You have lost one shoe. The bog will keep it for a thousand years.""","dry",hp=-2,people=b("rurik",15)+b("tora",18)),("CON",12)),
 c("Pull up the sheep fence and make a bridge of it","exp",o("""There is a fence made of woven branches beside you. You tear up a long piece and throw it out over the bog, and then one more. Now you can walk on it, if you are quick.

You lift out the lamb, and then the girl. Then you put the end of the fence in front of her father, who is still stuck. He looks at it. He looks at you. "That was clever," he says in a deep, slow voice. He pulls himself up, and he is trembling so much that the whole fence shakes.""","dry",people=b("rurik",18)+b("tora",14),xp=25),
 o("""You tear up a piece of the fence and throw it out. It lands on its edge and sinks. The next one lands on Rurik. But the third one lies flat, and you run across it before it has time to change its mind.

You get the girl and the lamb out together, in one big, wet lump. Behind you, forty sheep walk calmly out through the hole in the fence, and off to see the world.""","dry",people=b("rurik",14)+b("tora",14),flags=["ho_sheep_loose"]),("INT",12)),
 c("Throw one end of your cloak to Rurik, and form a chain with him","do",o(""""Hold this!" you shout, and throw him the cloak. He understands at once. He holds the cloak with one hand, and you hold the other end and lean out over the bog as far as you can, with his whole weight to keep you up. Your fingers reach the girl's wrist.

"Got you," you say. "I know," says Tora. Then her father pulls, with a strength you have never felt before, and you all fly backwards and land in the heather. He lies there with his arms around both of you. He does not seem to notice that one of you is a stranger.""","dry",people=b("rurik",20)+b("tora",14),xp=25),
 o(""""Hold this!" you shout, and throw him the cloak. You lean out over the bog and get hold of the girl's wrist. Then the cloak tears. For a moment you are hanging in the air with a child in one hand and half a cloak in the other.

You fall, but you fall forward, and you push Tora in front of you, right into her father's arms. Then somebody has to pull you out. It takes a long time, and you have to listen to a good deal of advice from a girl of six.""","dry",hp=-1,people=b("rurik",18)+b("tora",16)),("STR",12))),
"dry":st("""Rurik's house is a small hut, high up on the hill, with grass on the roof and sheep on all sides. He has put you by the fire with a blanket around you, and he has not said a word since the bog.

He washes his daughter's face. He combs the mud out of her hair with his big, scarred fingers, and he does it so carefully that she falls asleep standing up. He carries her to bed. When he comes back, he sits down with a bone needle and some wool, and goes on with something he is making. It is a mitten. It is very small, and it has a row of tiny sheep on it.

He sees you looking. His neck turns red. "She loses them," he says.

You sit and listen to the fire. "I lost her mother to a fever," he says suddenly, down into the wool. "Today I was in the mud and could not reach." The needle has stopped. "People here are afraid of me. They send the children home when I come to the well. You did not even think about it. Why not?\"""",
 c("Say: \"A dangerous man does not make mittens with sheep on them\"","talk",o("""He looks down at the mitten. For a moment you are afraid that you have hurt him. Then a deep, strange sound comes out of his chest, and it takes you a little time to understand that he is laughing. He holds a hand over his mouth so that he will not wake the child.

"Do not tell anybody," he says. "I have worked for years to look like this." When you go home that evening, you have a pair of dry socks on your feet. They have tiny sheep on them too.""",people=b("rurik",16),flags=["ho_rurik_socks"],gear_add=["Warm socks with small sheep on them"],xp=15)),
 c("Ask him to tell you about Tora's mother","talk",o("""He is quiet for so long that the fire has to be fed. "Signy," he says. "She laughed at everything. She laughed at me the first time I asked for her hand, and the second time too." He turns the needle over and over. "The third time I fell into the well. Then she said yes, because she was laughing too much to say no."

He looks up, surprised. "I have not told that to anybody," he says. "Oddveig, her mother, does not want to hear her name from me." When you leave, he follows you all the way down to the path with a torch.""",people=b("rurik",14),facts=["oddveig_signy"],xp=15)),
 c("Say nothing, and hold the ball of wool for him","do",o("""You lean over and take the ball of wool, so that it does not roll into the ashes. He looks at your hands, nods, and goes on working. That is how you sit, for a long time. It does not feel empty. It feels like resting.

When the mitten is finished, he puts it on his thumb and makes it bow to you, with a perfectly serious face. Then he seems to remember who he is, and hides it behind his back.""",people=b("rurik",18),xp=15))),
},[rurik,tora],pic="p5_3",who="rurik",flags=["ho_start_done"],time=["morning","midday"]))
A[-1]["steps"]["dry"]["pic"]="p1_4"; A[-1]["steps"]["dry"]["fx"]="fire"
A.append(S("ho_rurik2","The Wolf Night","Rurik has lit a warning fire on the hill. Go up to him","adv","pasture",{
"wolves":st("""There is a big fire on the hill tonight. In Alder Bay that means danger. When you come up, Rurik is standing outside the hut with a spear in his hand. All the sheep are pressed together against the wall, and they are completely silent. That is the worst part.

"Wolves," he says. "Five, maybe six. They have been hungry all winter." He points. Out in the dark there are pairs of green eyes. "Go home. This is not your fight."

"Papa," says a small voice from the door. Tora is standing there in her nightshirt with a wooden spoon in her hand. "Little Cloud is not here. I counted." Little Cloud is the lamb from the bog. Far down by the stream you hear it crying.

Rurik looks at the lamb's direction, at his flock, and at his daughter. If he goes, the wolves will take the others. If he stays, they will take the lamb. Tora understands it at the same moment as he does. She does not cry. She only looks at him, and then she looks at you.""",
 c("Run down to the stream after the lamb","adv",o("""You run through the dark with a burning branch in your hand. The lamb is standing on a stone in the middle of the stream. Between you and it stands a wolf. It is thin and grey, and it does not move.

You raise the fire, walk straight at it and shout as loudly as you can. The wolf looks at you as if you were very badly behaved. Then it turns and is gone. You carry the lamb up the hill inside your shirt, and feel two hearts beating in there, both of them much too fast.""","dawn",people=b("rurik",18)+b("tora",15),xp=30,flags=["ho_cloud_saved"]),
 o("""You run through the dark with a burning branch. You reach the lamb before the wolf does, but not much before. It jumps. You feel teeth in your arm, and you hit it on the nose with the branch until the sparks fly.

Then there is a roar behind you, and Rurik comes down the hill like a rock slide. The wolf disappears. He has left the whole flock to get to you. He looks at the blood on your sleeve, and his face goes quite white. "It was only a lamb," he whispers. "And I let you go down there alone." """,'dawn',hp=-4,people=b("rurik",22),flags=["ho_cloud_saved","ho_bitten"],xp=20),("DEX",12)),
 c("Stay with the flock and send Rurik after the lamb","talk",o(""""You are faster in the dark," you say, and take the spear out of his hands. "Go!" He looks at you, one single time, and then he runs.

You stand with your back to the wall and make yourself as big as you can. The green eyes come closer. You bang the spear against a kettle, you swear, you sing. Tora stands behind you and beats the wall with her spoon. Not one wolf dares to come into the light. When Rurik returns with the lamb over his shoulders, he finds two people who have lost their voices, and forty living sheep.""","dawn",people=b("rurik",20)+b("tora",20),xp=30,flags=["ho_cloud_saved"]),
 o(""""You are faster," you say, and take the spear. He runs. The green eyes come closer. You bang the spear against a kettle, and then the shaft breaks, and you are left with a stick.

A wolf gets hold of an old ewe and starts to pull. You take hold of the other end and pull back. You will never tell anybody how long you stood like that. When Rurik comes back with the lamb, you have won, and the ewe is extremely angry with you.""","dawn",hp=-2,people=b("rurik",18)+b("tora",16),flags=["ho_cloud_saved"]),("CON",12)),
 c("Frighten the wolves away with a trick","exp",o("""You remember what your aunt told you about wolves: they hate the smell of burning hair and the sound of iron. You throw a whole armful of raw wool on the fire. A thick, yellow, horrible smoke rolls down the hill. Then you and Tora beat on every pot in the house.

The green eyes go out, one pair after another. Down by the stream the lamb is still crying, so it is still alive, and Rurik can walk down and get it. He comes back with tears running down his face. "That is the smoke," he says. "It is mostly the smoke." """,'dawn',people=b("rurik",18)+b("tora",18),xp=30,flags=["ho_cloud_saved"]),
 o("""You throw a whole armful of raw wool on the fire to make a smoke that wolves hate. Then the wind turns. The smoke rolls straight into the hut, and the sheep go mad. They run in all directions, right over the wolves, who have never seen anything like it.

When it is over, you are lying on your back with hoof marks on your stomach. The wolves have fled. The lamb has come home by itself. "I had not thought of that," says Rurik, and gives you his hand.""","dawn",hp=-2,people=b("rurik",16)+b("tora",14),flags=["ho_cloud_saved"]),("INT",12))),
"dawn":st("""It is getting light. The wolves are gone. Tora sleeps on a pile of wool, with her arms around the lamb and the spoon still in her hand. You and Rurik are sitting on the doorstep, black with smoke, and share the last of the ale.

Then somebody comes up the path. It is a man with gold in his beard and a big smile that does not reach his eyes. "Ashmane!" he calls. "So this is where you hide!" Rurik gets to his feet so fast that the cup falls over.

"My old captain," he says to you in a low voice. "Hrafnar."

"We sail west in the summer," says Hrafnar. "Three ships. Silver, wine, traders who cannot fight. I need you in front, as in the old days." He looks around at the hut, the sheep and the sleeping child, and laughs. "Look at you! The man who took the gate at Dorestad! Do you smell of sheep because you like it?" He throws a purse of silver on the ground. "That is only for saying yes."

Rurik looks at the purse. It is enough to feed Tora for three winters. His hand is shaking.""",
 c("Stand up beside him, and let him decide","do",o("""You do not say anything. You only get up and stand close enough for your shoulders to touch. You feel him breathe in.

Then Rurik bends down, picks up the purse and puts it back in Hrafnar's hand. "I do smell of sheep," he says calmly. "I like it very much." Hrafnar stops smiling. He looks from the one of you to the other. "I see," he says. When he has gone, Rurik sits down heavily and leans his whole weight against you. "Thank you for not answering for me," he says.""",people=b("rurik",24),flags=["ho_hrafnar_no"],xp=25)),
 c("Ask Hrafnar how many of his men from last time are alive","talk",o("""Hrafnar's smile becomes stiff. "Men die," he says. "How many?" you ask again. "Of the ones who stood in front?" He does not answer. Rurik answers. "One," he says. "I was the only one."

It becomes very quiet on the hill. Hrafnar picks up his purse, spits and goes back down the path. Rurik stands and looks after him until he is only a dot. "I have never counted," he says. "Not out loud." Then he takes your hand, right there, in the daylight, and holds it as if it might break.""",people=b("rurik",26),flags=["ho_hrafnar_no"],xp=30),
 o("""Hrafnar laughs at you. "Who is this? Your new shepherd dog?" He gives you a push with two fingers, and you fall over a sheep.

The next thing you see is Hrafnar flying. He flies quite far. He lands in the water trough, and Rurik stands over him with his fists closed. Then he sees that Tora has woken up and is looking at him. Slowly, he opens his hands again. "Go home, Hrafnar," he says. "I have breakfast to make." """,people=b("rurik",22)+b("tora",5),flags=["ho_hrafnar_no"],hp=-1),("CHA",12)),
 c("Say that three winters of food is a good offer, and that he should think about it","talk",o("""Rurik looks at you, surprised. Then he turns around and looks at Tora for a long time. "She would have food," he says slowly. "And no father." He kicks the purse, so that it rolls down the hill, and the silver jumps out among the sheep. "No."

Hrafnar crawls around on his hands and knees for a good while, picking up coins. "You were right to say it," says Rurik to you when he has left. "I had to hear it from somebody I trust, before I could hear how wrong it was." """,people=b("rurik",16),flags=["ho_hrafnar_no"],silver=2,xp=15))),
},[rurik,tora],pic="p1_4",who="rurik",flags=["ho_rurik1_done"],time=["evening"],bond={"rurik":15}))
A[-1]["steps"]["wolves"].update(day=False,fx="fire"); A[-1]["steps"]["dawn"].update(day=True)
A.append(S("ho_rurik3","The Third Time","Rurik wants to show you something. He has washed his hair","talk","pasture",{
"well":st("""Rurik is standing outside the hut in a clean shirt. His hair is wet and combed. Tora is sitting on the roof with the lamb. "Papa has been talking to the sheep all day," she tells you. "He is practising."

"Tora," says Rurik. "Go and count something."

He takes you to a green place behind the hill, where you can see the whole fjord. He has put a blanket there, and bread, and a cheese that is much too big. He has also put down flowers. A sheep is eating them.

"I am not good at this," he says to the cheese. "I was married to somebody who did all the talking. Then I was alone, and I thought that this was my share, and that I had been given more than I deserved." He takes a deep breath. "But now I listen for your steps on the path. I make too much porridge, in case you come. I would like," he begins, and stops, and begins again. "I would like to ask if you." He has turned red all the way down into his shirt. He takes a step back to breathe. Behind him there is an open well.""",
 c("Grab him before he falls into the well","do",o("""You get hold of his belt with both hands. For a moment the two of you hang there, he over the well, and you with your heels in the grass. Then you pull, and he falls the other way, on top of you, and all the air goes out of you.

He looks at you from very close. "It is the same well," he says in a small voice. "The same as last time." You start to laugh, and then he does too, and you can feel it through his whole chest. A sheep comes over to see if anybody is hurt.""","asks",people=b("rurik",8),xp=20),
 o("""You reach for his belt, but you are too late. There is a scream, a splash, and then silence. You throw yourself down and look over the edge. Rurik is sitting down there, with water up to his neck and a flower on his head.

"I had something about the stars," he calls up. "I know," you call down. "Can you get a rope?" he asks. It takes a while. When he finally comes up, dripping and freezing, you put the blanket around him, bread crumbs and all.""","asks",people=b("rurik",10),xp=20),("DEX",12)),
 c("Take his hand and say: \"Yes, whatever the question is\"","talk",o("""He stops, with one heel over the edge of the well, and does not even notice. "I have not asked yet," he says. "I know," you say. "I have practised," he says. "I had something about the stars." "You can tell me later," you say, and pull him towards you.

He puts his big arms around you, slowly, as if you were something that might fly away. When he kisses you, you can feel that he is smiling. A sheep sneezes. Behind the hill you can hear Tora counting, out loud and quite wrong. "She will be busy until supper," says Rurik. """,'fire',romance="rurik",people=b("rurik",24)+b("tora",8),flags=["ho_rurik_love"],xp=20)),
 c("Tell him gently that you want to be his friend, and Tora's","talk",o("""He nods many times. His eyes are shining a little, but he does not look away. "That is also a thing I do not have many of," he says. He breaks the bread in two and gives you the bigger piece. "I am glad that you said it to me here, and not in front of the whole flock." The sheep beside you takes another flower.

You sit there and eat cheese until the sun goes down. When Tora comes running, she climbs up into your lap as if she had always sat there. "Did he say the thing about the stars?" she asks.""",people=b("tora",10),flags=["ho_rurik_friend"],xp=20))),
"asks":st("""You sit down in the grass, a good distance from the well. Rurik looks at his hands. He looks at the sheep. Then he looks at you.

"I had meant to ask you something before the well came into it," he says. "I will say it quickly now, before anything else can happen. Would you like to be more than friends?" He lifts one big hand. "You must say what you mean. I can take it. I have been hit by sheep.\"""",
 *(RUR:=[c("Say yes, and kiss him","talk",o("""\"Yes," you say. He nods slowly, as if somebody had given him something heavy and he had to find out how to hold it. Then he kisses you, very carefully, and you can feel that he is smiling.

"I had something about the stars, too," he says after a while. "You can tell me later," you say. Behind the hill you can hear Tora counting, out loud and quite wrong.""","fire",romance="rurik",people=b("rurik",16),flags=["ho_rurik_love"],xp=10)),
 c("Tell him that you want to be his friend","talk",o("""He nods many times. "That is also a thing I do not have many of," he says. He breaks the bread in two and gives you the bigger piece. You sit there and eat cheese until the sun goes down.

When Tora comes running, she climbs up into your lap as if she had always sat there. "Did he say the thing about the stars?" she asks.""",people=b("tora",10),flags=["ho_rurik_friend"],xp=10)),
 c("Say that you need some time to think","talk",o("""\"Good," says Rurik. He sounds almost relieved. "I needed four years. You can have a week. You can have two." He cuts you a piece of cheese as big as a boot.

You eat, and look at the fjord. It is not difficult to sit there. When you leave, he is putting a lid on the well.""",None,again=1,flags=["ho_rurik_wait"]))])),
"fire":st("""It is evening. Tora has gone to her grandmother's house in the village, with the lamb under her arm. The two of you are sitting by the fire in the hut. Without the child there it is very quiet, and Rurik does not know where to put his hands.

"You should know what you are getting," he says. He pulls up his sleeve and shows you a long scar. "This is from Frankia. This one is from a friend." He shows you his other hand. "This one is from a sheep. That one hurt the most." He looks at the fire. "I wake up at night sometimes. I make noise. You must not be afraid."

Then he says the thing he has really been thinking about. "If this is going to be real, we need Oddveig's blessing. She is Tora's grandmother, and I will not take the child away from her. She has not spoken one kind word to me since the funeral." He takes your hand and turns it over in his. "But that is tomorrow. Tonight there is only you and me. What would you like?\"""",
 c("Stay with him tonight","talk",o(""""You," you say. "And the sheep outside." He starts to laugh, and after that he is no longer shy at all.

In the night he wakes up with a shout. You put your hand on his chest and tell him where he is. He is on the hill. The sheep are sleeping. You are here. He lies still and listens to you, and then he sleeps until long after sunrise, for the first time in years.""",intimacy="rurik",people=b("rurik",20),xp=15),req={"flags":["ho_rurik_love"]}),
 c("Ask him what he had planned to say before the trouble with the well","talk",o("""He hides his face in his hands. But in the end he takes you outside, and points. "I was going to say that when I was at sea, I always looked for that one," he says. "The one that does not move. Because it always showed the way home."

He clears his throat. "And then I was going to say something about you. But I think you have understood it." You have. You stand there with your heads together until your feet are frozen, and then he carries you in, because he can.""",people=b("rurik",22),flags=["ho_star"],xp=15)),
 c("Say that you will go to Oddveig yourself","talk",o("""Rurik looks at you as if you had offered to go back to Dorestad with him. "She threw a fish at the last person who came to talk about me," he says. "It was frozen."

He goes to a chest and takes out a shawl of thin, grey wool. "Signy made this," he says. "I think her mother ought to have it. I have never dared to go there with it." He puts it in your hands. "Find out what she wants to hear before you go. Everybody else has said the wrong thing." """,people=b("rurik",16),flags=["ho_shawl"],facts=["oddveig_shawl"],gear_add=["Signy's grey shawl"],xp=15))),
},[rurik,tora],pic="p1_4",who="rurik",flags=["ho_rurik2_done"],not_flags=["ho_engaged","ho_married"],time=["midday","evening"],bond={"rurik":35},adult=True))
A[-1]["steps"]["fire"].update(pic="p1_1",fx="fire",day=False)
A[-1]["steps"]["well"]["alt"]=[{"flag":"ho_rurik_wait",**st("""Rurik is standing behind the hut in the clean shirt again. There is a heavy lid on the well now, and a sheep is standing on the lid.

"I am not asking," he says at once. "I only wanted to show you that it is safe to walk here." He straightens his shirt. "But I am still here. And I still make too much porridge. So if you have thought about it, I would like to know what you thought.\"""",*RUR)}]
A.append(S("ho_oddveig","The Oldest Woman in Alder Bay","Ask Oddveig for her blessing, so that you can marry Rurik","talk","well",{
"door":st("""Oddveig is the oldest woman in Alder Bay, and no bigger than a child. She sits on a bench outside her house with a knife and a pile of fish. She cuts off the heads without looking at them. She is looking at you.

"You are the one who is up on the hill all the time," she says. Chop. "With him." Chop. "I had one daughter. She could have married anybody. She chose a man who came home from raids with other people's blood on his boots. He promised me that he would look after her." Chop. "She was ill for nine days. He was at sea."

A fish head rolls down in front of your feet.

"Now I suppose that you are here to say how sorry you are. Everybody is so sorry. And then you are going to ask me to give you my granddaughter, and to smile while I do it." She sticks the knife into the bench, so that it stands there, shaking. "Go on, then. Say it.\"""",
 c("Ask her to tell you how Signy laughed","talk",o("""Oddveig's hand stops in the air. For a long time she says nothing. "Like a goose," she says at last. "She laughed like a goose. You could hear it all the way out on the fjord." Her mouth is shaking. "She fell off the bench at her own wedding. The goði had to stop, and wait."

And then the oldest woman in Alder Bay laughs, and it sounds like a goose too. She laughs until she cries, and she lets you sit down next to her and hold her fishy hand. "Nobody ever asks," she says. "They are all so terribly sorry." She dries her eyes. "She would have liked you. So. Yes, then. Yes." ""","yes",people=b("oddveig",30),flags=["ho_engaged","ho_with_rurik"],xp=30),req={"facts":["oddveig_signy"]}),
 c("Give her the shawl that Signy made","do",o("""You do not say anything. You only put the shawl in her lap. Oddveig wipes her hands, first on her apron and then on her sleeve, and then once more, before she dares to touch it.

She finds a small mistake in the corner, where the thread goes the wrong way. "She always did that," she whispers. "I told her a hundred times." She holds the shawl against her face. "He has kept it," she says through the wool. "All this time." When she looks up again, she looks older, but not so hard. "Tell him to come down and eat," she says. "And you too. It seems that we are going to be a family." ""","yes",people=b("oddveig",28)+b("rurik",10),flags=["ho_engaged","ho_with_rurik","ho_shawl_given"],gear_drop=["Signy's grey shawl"],xp=30),req={"facts":["oddveig_shawl"]}),
 c("Tell her that you will not take Tora away from her","talk",o(""""I have not come to take anything," you say. "Tora needs somebody who can teach her to use that knife." Oddveig looks at you with narrow eyes. "She is a child," she says. "She has already asked me," you say.

The old woman makes a sound in her nose. "Signy was five," she says. She pulls the knife out of the bench, dries it and looks at it. "Every other day," she says. "She sleeps here every other day. And you will bring me milk." You nod. "Then you may have him," says Oddveig. "The gods know that somebody must." """,'yes',people=b("oddveig",18),flags=["ho_engaged","ho_with_rurik"],xp=35),
 o(""""I am so sorry about your daughter," you begin. You can hear how wrong it is while you are saying it. Oddveig closes her eyes. "There it was," she says.

She takes a fish by the tail. You see what she is about to do, but it is too late. It hits you right across the face. "Come back when you have something to say that I have not heard two hundred times!" she shouts after you. From the well you can hear Drifa laughing. Perhaps you should ask her what the old woman wants to hear.""",None,again=1,people=b("oddveig",-3),hp=-1),("WIS",16))),
"yes":st("""In the evening there are five of you around Oddveig's table: you, Rurik, Tora, the lamb and Oddveig herself. Nobody has said anything for a long time. Rurik is sitting on the edge of his chair as if it might bite him.

"You were at sea," says Oddveig suddenly.

"Yes," he says.

"I have been angry about that ever since Signy died." She pushes the fish around on her plate. "She was the one who sent you. She told me so. She said that you had to go, because we needed the silver, and that she only had a little cold. I have never told you that. I ought to have."

Rurik puts down his knife. He does not say a word, but his whole face falls apart. Tora looks from one to the other. Then she climbs down from her chair, goes around the table, and puts the lamb in his lap. "Hold her," she says. "It helps.\"""",
 c("Put your arm around him","do",o("""You put your arm around his back and feel how he is shaking. After a while a small, hard hand lands on top of yours. It is Oddveig's. She has come all the way around the table. "Well, well," she says gruffly. "Well, well."

That is how you stand there, all in a heap, until the lamb begins to eat Rurik's sleeve. "We must have a wedding soon," says Oddveig, and dries her nose. "I am too old to stand here all day." """,people=b("rurik",20)+b("oddveig",15)+b("tora",10),xp=20)),
 c("Take Tora out to look at the stars, so that they can talk","talk",o("""You take the girl by the hand and go out. She holds the lamb by a string. "Are you going to live with us now?" she asks. "Would you like that?" you ask. She thinks about it for a long time. "Can you make braids?" she asks. "Not very well," you say. "Papa can teach you," says Tora.

When you come in again, Rurik and Oddveig are sitting side by side on the bench. They have both been crying, and they are laughing at something. He is telling her about the well.""",people=b("tora",20)+b("rurik",18),xp=20)),
 c("Lift your cup and drink to Signy","talk",o("""You stand up and lift your cup. "To Signy," you say. "I would have liked to hear her laugh." There is a terrible second when nobody moves. Then Rurik snorts. "Like a goose," says Oddveig behind her hand. "She laughed like a goose." "What does a goose sound like?" asks Tora.

All three of you show her at the same time. The neighbours come out to see who is killing the poultry. For the first time since the funeral, the name is said out loud in that house, again and again, all evening.""",people=b("oddveig",20)+b("rurik",20)+b("tora",10),xp=20))),
},[odd,rurik,tora],pic="p1_2",who="oddveig",flags=["ho_rurik_love"],not_flags=["ho_engaged","ho_married"],time=["morning","midday"]))
A[-1]["steps"]["yes"].update(pic="p1_1",fx="fire",day=False)
A.append(S("ho_visit_rurik","A While with Rurik","Help Rurik and Tora with the sheep","talk","pasture",{
"v1":st("""Today the wool is going to be cut. Rurik sits on the grass with a sheep between his knees, and works so gently that it has fallen asleep. Tora sits beside him and gives names to everything that comes off.

"You can take that one," says Rurik, and nods towards a big ram with curled horns. The ram looks at you. It has clearly been told about you, and it does not agree. "His name is Jarl," says Tora. "He bites.\"""",
 c("Cut the ram's wool","do",o("""You walk up to the ram without looking him in the eyes. You scratch him behind the horns, where he cannot reach by himself. After a while he leans against you with a deep sigh, and you can begin to cut.

"He has never done that," says Rurik. He has completely forgotten his own sheep, which wakes up and walks away with half its wool on.""",people=b("rurik",11)+b("tora",4),silver=1,xp=8),
 o("""You take one step towards the ram. The ram takes six towards you. You find out that you can run faster than you thought, and that the fence is higher than you thought.

"He likes you," calls Tora. "Otherwise he would have used the horns." Rurik helps you down. He is trying hard to look worried, but his shoulders are shaking.""",people=b("rurik",9)+b("tora",5),hp=-1),("WIS",12)),
 c("Play with Tora, so that Rurik can work in peace","talk",o("""Tora decides that you are a troll. You have to roar and be afraid of light. She rides on your back three times around the hut and defeats you with a wooden spoon.

When you finally get up, with grass in your hair, Rurik is standing there with a pair of wool shears in his hand. He has stood there for some time. He quickly begins to cut a sheep that he has cut already.""",people=b("rurik",10)+b("tora",12),xp=5))),
"v2":st("""It is raining, and the three of you are sitting inside the hut. Tora is going to have her hair braided, and she will not sit still. "Tell a story," she commands, and points at you. "With a monster. But it must be kind in the end."

Rurik looks at you over her head, with a comb in his mouth. He looks as if he would like to hear it too.""",
 c("Tell a story about a kind sea monster","talk",o("""You tell them about a monster so big that it was lonely, because everybody thought it was an island. Tora sits quite still with her mouth open. The braid gets finished. "And then?" she says. "And then somebody built a house on it," you say, "and lit a fire, and it was warm for the first time."

It is quiet for a moment. "That is a good story," says Rurik. His voice is a little thick. He has made two braids too many.""",people=b("rurik",12)+b("tora",10),xp=8),
 o("""You tell them about a sea monster, but you make it a little too good. Tora does not dare to go to bed. She does not dare to go to the pot either, because it has water in it.

In the end all three of you have to sing to it. "Kind monster," sings Rurik, in a voice like a millstone, and looks at you over her head. You are going to pay for this.""",people=b("rurik",9)+b("tora",8)),("CHA",12)),
 c("Ask Rurik to teach you how to braid","do",o("""He takes your hands and puts them in the right places. "Over," he says. "Under. Not so hard." His chin is almost resting on your shoulder. Tora looks up. "Why are you breathing like that, Papa?" she asks.

The braid is crooked, with a big lump in the middle. Tora feels it with both hands. "It is the best one I have had," she says kindly.""",people=b("rurik",12)+b("tora",8),xp=5)))
},[rurik,tora],start=["v1","v2"],pic="p1_4",who="rurik",flags=["ho_rurik1_done"],not_flags=["ho_married"],time=["midday"],repeat=True))
# ---------------------------------------------------------------- exploring
A.append(S("ho_mound","A Knock from Below","Look closer at the old green mound","exp","mound",{
"knock":st("""Behind the last field there is a round, green mound. Nobody cuts the grass on it, and nobody lets their animals walk there. The old people say that the hidden folk live inside: people who look almost like us, but whom you can see only when they want it. You must be polite to them, and never throw hot water on the ground without a warning.

Today there is a small silver spoon lying in the grass. It is as thin as a leaf, and it is warm, although the sun has not been here yet.

You bend down to look at it. Then you hear a sound from inside the mound. Somebody is knocking. Three slow knocks, and then a pause, as if somebody was listening. And then a woman's voice, quite close, just below your feet.

"Excuse me," it says. "Are you standing on my roof?\"""",
 c("Say sorry, and step down politely","talk",o(""""Thank you," says the voice. "The dust falls into the soup." When you turn around, there is a woman standing behind you. She wears a blue skirt, and she is beautiful in a way that makes you a little cold. The grass is not pressed down where she stands.

"Most people run," she says. "One of them wet himself. You said sorry." She holds out her hand, and you give her the spoon. "I have lived next to your family for four hundred years," she says. "Your great-grandmother borrowed a pot from me. I have not forgotten it." """,'deal',xp=20,flags=["ho_hid_polite"])),
 c("Put the spoon back exactly where it was","do",o("""You have heard enough stories to know what happens to people who take such things. You put the spoon back, just as it was, and take three steps away.

"That was a test," says the voice, and it sounds a bit disappointed. "Your cousin failed it. That is why he has such ears." Now she is suddenly standing there, a woman in a blue skirt, with eyes like deep water. The grass is not pressed down where she stands. "You are the first one in sixty years," she says. "I hardly know what to do now." """,'deal',xp=20,flags=["ho_hid_polite"])),
 c("Knock back","adv",o("""You knock three times on the grass. It becomes completely silent. Then there is laughter down there, and it is not only one voice, but many. Children too.

"It knocked!" somebody whispers. "Mother, the one on the roof knocked!" The next moment a woman in a blue skirt is standing in front of you, trying to look strict. Behind her, five small faces look out of the hill, where there was no door a moment ago. "They have never seen one of you from the front," she says.""","deal",xp=25,flags=["ho_hid_children"]))),
"deal":st("""The woman walks around you once and looks at you from all sides. "You are going to fill the house over there," she says. "I heard it through the ground. The old one is very loud." She means your aunt.

"I am tired of the quiet, too," she goes on. "It was better when there were children in the grass above us. So I will help you a little. But we never give anything away for free. It makes us ill." She holds up three fingers.

"You can give me a promise: a bowl of porridge with butter, here, on every longest night, for as long as you live. You can give me a memory: one day of your life that you will never remember again. Or you can give me nothing, and I will give you nothing, and we part as good neighbours." She smiles. Her teeth are very white. "Think well. I hold people to their word.\"""",
 c("Promise the porridge","talk",o(""""With butter," she says. "With butter," you say. She spits in her hand, and so do you, and her hand is as cold as a stone in the shade.

"Then listen," she says. "When there is a child in the cradle over there, I will sit beside it on the nights when you are too tired. You will hear somebody singing. Do not get up. And do not turn around." Then there is only a green mound, and a warm silver spoon that has somehow ended up in your pocket.""",flags=["ho_hid_porridge"],gear_add=["A warm silver spoon"],xp=25)),
 c("Try to bargain for something better","exp",o(""""Porridge every other year," you say, "and you stop hiding my aunt's knives." The woman stares at you. Then she laughs, and all the birds in the field fly up. "How did you know that it was us?"

She gives you her hand. "I like you," she says. "You are cheeky. When you need me most, knock three times on the ground, wherever you are. I will come to you once. And when there is a child in your house, you may hear me singing beside the cradle. Do not turn around." When you get home, there are eleven knives lying in a neat row on the doorstep. Bergny looks at them for a long time and decides not to ask.""",flags=["ho_hid_favour","ho_hid_porridge"],people=b("bergny",5),xp=35),
 o(""""Porridge every other year," you try. Her smile disappears. The wind stops. "Do you think that I am selling fish?" she says softly.

You say quickly that every year is quite all right. With extra butter. "Extra butter," she repeats, and writes it down on something you cannot see. "Then I will sing beside your cradle, when there is a child in it. Do not turn around when you hear me." When you get home, you find that you are wearing both of your shoes on the wrong feet, and it takes you all evening to get them off.""",flags=["ho_hid_porridge"],xp=15),("CHA",12)),
 c("Say thank you, but that you want to be neighbours without a bargain","talk",o("""She puts her head to one side. "That is the most expensive answer," she says, "because now I have to be nice for no reason at all." But she does not look angry. She picks a small, blue flower and puts it behind your ear.

"It will not fade as long as you keep good peace with those who live around you," she says. "Above and below." Then you are alone. The flower is still there. It smells of rain.""",flags=["ho_hid_flower"],gear_add=["A blue flower that does not fade"],xp=20)),
 c("Give her the memory: one day of your life","adv",o("""\"Which day will you take?" you ask. "You will not know that," she says. "That is what it costs." She lays a cool finger on your forehead, and it is over before you have time to be afraid. "It was a lovely day," she says. She sounds almost sorry. "When you need me most, knock three times on the ground, wherever you are. I will come to you once."

When you get home, your aunt has taken a tiny red cloak out of the chest. "Do you remember when you wore this to the market?" she asks. "You ate nine honey cakes, and you were sick in the jarl's hat!" She laughs so much that she has to sit down. You laugh too. You do not remember any of it. But you ask her to tell it again, from the beginning, and she does.""",flags=["ho_hid_favour","ho_hid_memory"],people=b("bergny",8),xp=30))),
},[],pic="p7_2",flags=["ho_start_done"]))
A.append(S("ho_stone","The Stone Behind the Moss","Scrape the moss off the old rune stone","exp","grove",{
"moss":st("""In the grove outside the village, where people bring gifts to the gods, there stands a tall stone. It leans to one side and is completely covered with moss. Everybody walks past it. Most people have forgotten why it stands there.

You take a stick and start to scrape. Under the moss there are lines. They are runes, cut deep into the stone, and there is still a little red paint left in the bottom of them.

An old man in a clean cloak comes over. He is the goði, the man who leads the offerings to the gods here. "My teacher told me to leave that one alone," he says. "He said that it was a sad stone. But he could not read, so I do not know how he knew it."

You can see that somebody has written a long text. At the bottom there is a picture of a house, with a line of small people in front of it. One of them has been scratched out.""",
 c("Read the runes","exp",o("""You follow the lines with your finger, and slowly they become words. "Bergny's father," you read aloud, "raised this stone for his sister Asa. She filled the house by the bay with children that were not her own. Nine she fed. Nine called her mother. No one is alone who opens the door."

The goði has taken off his hat. "That is your house," he says. You look at the little scratched-out figure at the end of the row, and you see now that it has not been scratched out at all. Somebody has worn it down by touching it, again and again, for years.""",facts=["asa_stone"],xp=30,flags=["ho_asa"]),
 o("""You follow the lines with your finger, but time and rain have eaten half of them. You can read "Bergny's father", and "sister", and "nine". And then a word that is either "mother" or "cheese".

"I hope it is mother," says the goði. When you tell your aunt about it at supper, she puts down her spoon. "That was Asa," she says. "My father's sister. She took in nine children whom nobody wanted. In this house. Has nobody ever told you that?" She has to go out and look at the weather for a while.""",facts=["asa_stone"],people=b("bergny",10),flags=["ho_asa"],xp=15),("HIS",12)),
 c("Clean the whole stone, and paint the runes red again","do",o("""It takes the whole day. The goði fetches red paint, and after a while people begin to stop. An old man takes a brush. A child holds the bucket. When the sun goes down, the stone stands there and shines as if it had been raised this morning.

Then your aunt comes. She reads slowly, with her lips. "Aunt Asa," she says. "She took in nine children whom nobody wanted. I sat in her lap." She puts her hand flat on the stone, on a small figure that is quite worn down, just there, where her hand fits.""",facts=["asa_stone"],people=b("bergny",20),renown=1,flags=["ho_asa"],xp=25)),
 c("Leave a gift at the stone, and let it be","talk",o("""You put down the best thing you have in your pocket, which is a piece of cheese. The goði nods, as if that was quite right.

When you look back from the edge of the grove, there is a small boy standing by the stone. He is thin, and his clothes are too big. He looks around, takes the cheese and eats it in two bites. Then he sees you, and is gone like a hare. You have never seen him in the village before.""",flags=["ho_boy_seen"],silver=-1,xp=20,alt={"flag":"ho_boy_done","text":"When you look back from the edge of the grove, Leif is standing beside the stone with the cheese in his hand. \"I thought that somebody ought to eat it,\" he says. You break it in two, and you eat it there together, with your backs against the stone."}))),
},[berg],pic="p2_2",flags=["ho_start_done"]))
A.append(S("ho_boy","The Boy Who Takes Cheese","Somebody is stealing food from the woodshed","exp","home",{
"shed":st("""For three nights somebody has been stealing food from your woodshed. Tonight your aunt wakes you up with a frying pan in her hand. "He is in there now," she whispers. "I will hit him, and you can ask the questions."

You open the door. Behind the firewood sits a boy, perhaps eight years old, with a whole cheese in his arms. He is so thin that his eyes look too big. When he sees the frying pan, he does not run. He only puts his arms over his head and waits.

Bergny lowers the pan.

"I was going to pay," says the boy very quickly. "I have worked for it. I have stacked the wood." It is true. The whole pile has been stacked again, neatly, with the bark up. "My name is Leif. We came with a ship, me and my father. He became ill. They said that they would come back for me." He looks down at the cheese. "That was before the snow.\"""",
 c("Ask him if he would like to sleep in a real bed","talk",o("""He looks at you as if the question was a trap. "What does it cost?" he asks. "You must stack the wood," you say. "I have already done that," says Leif. "Then you have paid," says your aunt. Her voice is quite strange.

He falls asleep at the table, with the spoon in his mouth. Bergny carries him in and tucks the blanket around him. Then she sits down and counts the chairs, silently, with one finger. "One," she says.""",people=b("bergny",20),flags=["ho_leif_home"],xp=30)),
 c("Let him keep the cheese, and find him a place in the village","talk",o("""You give him bread to go with the cheese. The next day you walk from door to door with him. The smith looks at the boy's hands, and then at his own son, who has just knocked over the water barrel. "Can you carry things without dropping them?" he asks. "Yes," says Leif. "By Thor," says the smith, "come in!"

After that you see him every day, black in the face and well fed. Every time you go past, he straightens his back a little.""",people=b("bergny",8),flags=["ho_leif_smith"],renown=1,xp=25)),
 c("Try to find out what happened to his father's ship","exp",o("""You go down to the harbour with the boy and ask everybody who has been at sea. In the end an old fisherman nods slowly. "The ship with the green sail," he says. "It went down in the first storm. Nobody came ashore."

Leif stands quite still. "So they did not leave me," he says. "They were coming back." You have never thought that such a thing could be a comfort. He puts his cold little hand into yours, and does not let go all the way home. Your aunt has already made up the bed.""",people=b("bergny",15),flags=["ho_leif_home","ho_leif_knows"],xp=35),
 o("""You ask everybody in the harbour, but nobody knows anything for certain. One says that the ship went east. Another one says that it was never here. Leif gets smaller and smaller beside you. "It does not matter," he says.

"It does," you say. "I will go on asking, every time a new ship comes in." He looks up at you, to see whether you mean it. You do. When you get home, Bergny has set out a bowl for him. Nobody says anything about how long he is going to stay.""",people=b("bergny",15),flags=["ho_leif_home"],xp=20),("INT",12))),
},[berg,P("leif","Leif","man",8,"A boy who was left behind when his father's ship never came back.","Belong to somebody.","Always thinks that he has to pay.","a8_1",["the boy=Leif","The boy=Leif"])],pic="p1_3",who="leif",flags=["ho_start_done"],time=["evening"],day=3))
A[-1]["steps"]["shed"]["day"]=False
# ---------------------------------------------------------------- work
W={"STR":("You spend the day carrying stone for a new wall. One of the stones is as big as a calf, and three men have already given up on it. They are sitting on the grass, waiting to see what you will do.","You bend your knees, take hold and lift. Something cracks, but it is not you. The men get up, one after another, and take off their caps. You are paid for three.","You get it up to your knees. Then it decides to go home again, and it goes over your toe. You get your pay, but you have to walk home on your heels."),
"DEX":("The fishermen need somebody with quick fingers. The big net has torn, and the herring are standing thick in the bay right now. If the net is not whole before the tide turns, the whole catch is lost.","Your fingers fly. You tie the last knot while they are already pushing the boat out. They come back with so much fish that the boat almost sinks, and you get a whole basket for yourself.","You tie so fast that you tie yourself into the net as well. They do not notice until they are about to throw it out. You do get paid, but it takes a while before anybody can say it without laughing."),
"CON":("You are given the job that nobody else wants: standing in ice-cold water to your waist all day, to set down the poles for a new pier. The others work for an hour at a time. The foreman asks how long you can stand it.","You stand there until it is done. When you come up, your lips are blue, but the poles stand like trees. The foreman gives you his own dry cloak, and extra silver.","You manage half the day. Then your teeth chatter so hard that nobody can hear the orders. They carry you to the fire and pay you for the half."),
"INT":("Two traders are quarrelling so loudly that the whole market has stopped. They have bought a load of furs together, and now they cannot agree on who owes what. One of them has already taken out his knife. Somebody pushes you forward: you are good with numbers.","You lay it all out with pebbles on the ground, so that both of them can see it. It turns out that they owe the same amount to a third man, who is trying to walk away very quietly. They pay you well.","You lay it all out with pebbles, but a hen eats two of them. After that nobody can agree on anything. They pay you a little to go away."),
"WIS":("A farmer comes to you because his best cow will not eat. He has tried herbs, songs and shouting. If the cow dies, his children will have no milk this winter. He stands there, turning his cap round and round in his hands.","You do not look at the cow. You look at what the cow is looking at. The calf has been moved to the other side of the wall. When you open the gate, both of them start to eat. The farmer pays you, and hugs the cow.","You listen to the cow, feel its stomach and nod wisely. Then it sneezes on you, and starts to eat. You have no idea why. You take the silver, and say that it was hard work."),
"CHA":("There is a feast in the hall, and the man who was going to entertain the guests has lost his voice. Sixty people are sitting there, banging their cups on the tables. Somebody pushes you up on a bench. It becomes quiet. They are all looking at you.","You tell them about the goat on your roof. You act out the goat, the aunt and the porridge. People laugh so much that somebody has to be carried out. It rains small pieces of silver.","You tell them about the goat on your roof, but in the middle of it you forget how it ends. Then you fall off the bench. It is the best thing that has happened all evening, and they want you to do it again.")}
EASY={'STR': 'You leave the big stone alone and carry the smaller ones. By evening the wall is high enough to sit on. All four of you try it, one after another, with great seriousness. "That is a good wall," says one of them.',
'DEX': 'You mend the net knot by knot, without hurrying. Half of the herring get away. But the boat goes out one last time before the tide turns, and there is enough fish for everybody who helped.',
'CON': 'You take turns in the water with the others, and sit with your feet by the fire in between. Somebody passes a cup around. The last pole is standing before the sun goes down, and nobody has lost a toe.',
'INT': 'You ask the two traders to put away the knives first. Then the three of you count the furs together, out loud. In the end they agree about everything, except who started it.',
'WIS': 'You ask the farmer what has changed since last week. He thinks hard. "I moved the calf," he says at last, and then he hears it himself. By evening the cow and the calf are eating side by side.',
'CHA': 'You do not stand on the bench for long. You go from table to table and ask each of them for their best story. Soon they are all interrupting each other, and the man who lost his voice can eat his supper in peace.'}
A.append(S("ho_work","A Day's Work","Work for silver","do","village_any",{k:st(t,
 c("Do your very best","do",o(w,None,silver=5,xp=10),o(l,None,silver=2,hp=-1 if k in("STR","CON") else 0),(k,12)),
 c("Work at your own pace, and talk to the others","talk",o(EASY[k]+"""

You go home with silver in your purse and sore shoulders. Somebody waves to you from a doorway, and you find that you know the name.""",None,silver=3,people=b("bergny",1))),pic=p) for (k,(t,w,l)),p in zip(W.items(),["p2_4","p3_2","p4_3","p3_1","p1_3","p2_1"])},[],start_by="stat",repeat=True,flags=["ho_start_done"],time=["morning","midday"],pic="p1_2"))
A[-1]["at"]="well"
for s in A[-1]["steps"].values():
    for h in s["choices"]:
        for r in(h["win"],h["lose"]):
            if r and r["effects"].get("hp")==0: del r["effects"]["hp"]
# ---------------------------------------------------------------- wedding, winter, child
A.append(S("ho_wedding","Six Barrels and a Hammer","Today you are getting married! Go to the hall","adv","hall",{
"run":st("""The whole of Alder Bay is standing in the meadow below the hall. Your aunt has brewed six barrels of ale. By old custom, a wedding begins with a race: the two families run from the meadow up to the hall, and the side that comes last must serve the other side with ale all night long.

{partner.name} is standing at the other end of the line, in fine clothes, with flowers in {partner.his} hair, and is making a face at you. "I hope that you like carrying beer!" {partner.he} calls.

"Do not embarrass me," says Bergny. She has tied up her skirt, and she is swinging her arms like a wrestler. She is not young any more, and she means to win.

Somebody blows a horn. Everybody starts to run at the same time. Your aunt uses her elbows. Halfway up the hill you see {partner.name} right beside you, laughing and out of breath. {partner.He} is one step ahead.""",
 c("Run as you have never run before","do",o("""You put your head down and run. You pass {partner.name}. You pass the smith. You hit the door of the hall with both hands, and turn around just in time to catch your aunt, who does not know how to stop.

"WE WON!" roars Bergny, with her hair standing straight up. {partner.name} bends over with {partner.his} hands on {partner.his} knees. "All right," {partner.he} gasps. "What would you like to drink, my darling?" ""","hall",flags=["ho_won_race"],people=b("bergny",10)+b("partner",8),xp=20),
 o("""You put your head down and run, and therefore you do not see the goat. It is the same goat. You fly over it in a big arc and land in the arms of {partner.name}, who has turned around to see where you were.

{partner.He} does not run on. {partner.He} carries you the last part of the way, while everybody cheers, and puts you down exactly on the doorstep, so that nobody can say who won. "We shall both have to carry beer," {partner.he} says.""","hall",people=b("partner",14),xp=15),("DEX",12)),
 c("Take {partner.name}'s hand, and cross the line together","talk",o("""You reach out your hand. {partner.name} looks at it, and then at you, and takes it. You slow down until you are walking, side by side, while the whole village thunders past you up the hill.

It becomes quite quiet around you. You can hear the grass, and your own breath. "This is the only quiet moment we shall have today," says {partner.name}. "Let us walk slowly." When you finally come up to the hall, both families are quarrelling about who won, and nobody has noticed that you were missing.""","hall",people=b("partner",18),xp=15)),
 c("Pull at {partner.name}'s belt, so that {partner.he} loses the lead","do",o("""You get hold of the belt and pull. {partner.name} screams, turns around and grabs your belt too. Then you both roll down the hill, over and over, through the flowers and straight into the legs of the goði.

He looks down at you over his long, white beard. You have grass in your mouth, and {partner.name} has lost a shoe. "I see that you have already started," he says. "Shall we say that you both lost?" ""","hall",people=b("partner",12),flags=["ho_rolled"],xp=15))),
"hall":st("""It becomes quiet in the hall when the goði lifts his hand. The two of you exchange swords, as the custom is: you give {partner.name} an old one, to keep for your children, and you get a new one, to protect the house with. Then you exchange rings, on the points of the swords, without dropping them. Almost.

Now a hammer is to be laid in {partner.name}'s lap. It is the sign of Thor, who protects the home. The goði reaches out his hand for it. He looks under the table. He looks behind the barrel. He becomes quite pale.

"It is gone," he whispers.

People start to mumble. A wedding without the hammer is a very bad sign. Some of the old ones are already getting up from the benches. You see your aunt grip the edge of the table. And {partner.name}, who has not been afraid all day, takes your hand hard under the cloth. "Do something," {partner.he} whispers. "Please.\"""",
 c("Look at the children under the table","exp",o("""You bend down and lift the tablecloth. Four children look back at you. In the middle of them stands the smith's youngest, who is hitting a nut with the holy hammer of Thor. The nut has not given up yet.

"Good people!" you shout, and lift up the boy, the hammer and the nut. "The hammer has already found the children!" There is a moment's silence. Then the whole hall roars with laughter, and the old ones sit down again and nod. There could not be a better sign.""","night",people=b("partner",12),renown=1,flags=["ho_good_sign"],xp=25),
 o("""You look under the table, but all you find is your aunt's shoe. Then there is a loud crash behind you. A small boy has dropped the holy hammer of Thor into the biggest barrel of ale, from quite high up. The barrel bursts.

The ale runs out over the floor like a brown river. The hammer comes floating, no, sliding, and stops against {partner.name}'s foot. It is so quiet that you can hear it drip. "Well," says the goði. "It came by itself." """,'night',people=b("partner",10),flags=["ho_wet_sign"],xp=15),("PER",12)),
 c("Ask the smith for his own hammer","talk",o("""You climb up on the bench. "What is Thor's hammer?" you say. "It is a tool! It was made by smiths, and it is used for work." You point at the smith. "Is there anybody here who has protected more homes in this village than the hammer he has got in his belt?"

The smith turns as red as his own fire. He dries the hammer on his shirt, seven times, before he lays it in {partner.name}'s lap. It is heavy and black, and it has made every nail in this hall. Nobody is mumbling any more. A few of them are blowing their noses.""","night",people=b("partner",14),renown=1,flags=["ho_smith_hammer"],xp=30),
 o("""You climb up on the bench to make a speech, but you step on your own cloak and fall forward, straight into the smith. His hammer falls out of his belt, flies through the air and lands softly in {partner.name}'s lap.

Nobody says anything. {partner.name} looks at the hammer. The goði looks at the roof, as if he was waiting for a message. "Thor has spoken," he says at last, and you can see that he is deciding to believe it.""","night",hp=-1,people=b("partner",10),flags=["ho_smith_hammer"],xp=15),("CHA",12)),
 c("Knock three times on the floor, and ask your neighbour below for help","adv",o("""You kneel down and knock on the earth floor. Everybody stares at you. For a moment nothing happens. Then something knocks back.

All the lamps in the hall go blue, and then yellow again. In {partner.name}'s lap lies a hammer of silver, no longer than a finger, and as warm as a hand. In the doorway stands a woman in a blue skirt. She lifts her cup to you, drinks, and is gone. It is so quiet that nobody dares to swallow. "That," says old Oddveig from the corner, "is how weddings were in my day." ""","night",people=b("partner",16),flags=["ho_silver_hammer"],renown=2,xp=35),req={"flags":["ho_hid_favour"]})),
"night":st("""The feast goes on until the lamps burn down. Your aunt dances with the smith. Drifa plays the drum until the skin breaks, and the goði falls asleep under the table with a flower in his ear.

Then six witnesses follow you home with torches, as the law says that they must, so that everybody can swear that the two of you went in through the same door. They sing songs that make even your aunt blush. "Out!" she shouts at last, and closes the door behind them. She has decided to sleep in the hall tonight, she says. She has heard that the benches are very good.

And then it is quiet. You are standing in your own house. The fire is burning low. {partner.name} is standing in front of you with grass in {partner.his} hair, and looks at the table, where somebody has put flowers on every single chair.

"So," says {partner.he}, and suddenly sounds a little shy. "Now we live here.\"""",
 c("Carry {partner.him} over to the bed, and blow out the light","do",o("""{partner.name} is heavier than you had thought, and you hit your knee on a chair. "Leave it," says {partner.name} into your neck, and laughs. "Leave the chair."

Late in the night you lie awake and listen to somebody else's breath in the house that was so quiet. Outside, the whole of Alder Bay is still singing, completely out of tune.""",marry="partner",intimacy="partner",flags=["ho_married"],people=b("partner",20),xp=30)),
 c("Sit down by the fire and talk until it gets light","talk",o("""You are both much too tired, and much too awake. So you sit down on the floor in front of the fire, with the blanket around you, and eat the rest of the honey cake with your fingers.

You talk about everything. You talk about what you are afraid of, and what the first child ought to be called, and who has to go out to the goat in the morning. When the sun comes up, you are lying there, in the middle of the floor, with your shoes on and {partner.name}'s head on your chest. That is how your aunt finds you. She closes the door again, very quietly.""",marry="partner",flags=["ho_married"],people=b("partner",22),xp=30))),
},[part,berg],pic="p5_2",flags=["ho_engaged"],not_flags=["ho_married"],time=["morning","midday"],adult=True))
A[-1]["steps"]["hall"].update(pic="p2_1"); A[-1]["steps"]["night"].update(pic="p1_1",fx="fire",day=False,extra=[{"flag":q,"kids":z,"text":t,"after":"She has heard that the benches are very good."} for q,z,t in[("ho_leif_home",0,"Leif is sleeping at the smith's house. He has been looking forward to it all week."),("ho_with_rurik",0,"Tora has gone home with Oddveig and the lamb."),("",1,"The rest of the household is asleep there already.")]])
A.append(S("ho_winter","The Longest Night","Winter has come. A storm is building up","adv","home",{
"storm":st("""Winter has been hard on Alder Bay this year. The snow lies up to the edge of the roof. Tonight is the longest night of the year, and the storm is so strong that the house is groaning like a ship.

You are sitting close together around the fire: you, {partner.name} and your aunt. The food is running out. There is one sack of barley left, half a cheese, and a ham that Bergny has hidden and thinks that nobody knows about.

Then somebody knocks on the door. It is hardly a knock, more of a scratching. "Do not open," says your aunt. "Nobody is out in this weather. Nobody living."

It scratches again, lower down. Then you hear a voice, almost gone in the wind. It is asking for shelter. You cannot hear if it is a man, a woman or something else. {partner.name} has got up, and has taken the axe from the wall. {partner.He} looks at you. It is your house now. It is your door.""",
 c("Open the door","adv",o("""You lift the bar, and the storm throws the door open. Outside lies a woman, half covered with snow. She is holding something in her arms, under her cloak. It is a small bundle, and it is alive.

{partner.name} drops the axe. Together you drag her in and shut the door. Your aunt has already taken out the ham. "I was keeping it for an emergency," she says without looking at anybody. The woman's name is Alvild. Her house burned down two days ago, and she has walked here with the child on her breast.""","guest",people=b("partner",12)+b("bergny",10),xp=25)),
 c("Ask who it is, and listen well before you open","exp",o("""You put your ear against the door. "Who are you?" you shout. "Alvild," says the voice. "From Birch Farm. It has burned down. I have a child with me." And behind the voice you hear something no ghost can copy: a baby with the hiccups.

You throw the door open. You carry the woman in, and {partner.name} takes the child, and holds it inside {partner.his} shirt until it stops being blue. "How did you know that they were alive?" asks your aunt. "The dead do not have the hiccups," you say.""","guest",people=b("partner",14),xp=30),
 o("""You put your ear against the door and listen. You hear wind. You hear a voice that says something about fire. It does not sound right. You stand there for a long time, and cannot decide.

Then {partner.name} pushes you aside and pulls the door open. A woman falls in over the doorstep, stiff with cold, with a baby in her arms. "One more minute," says {partner.name} in a low voice while {partner.he} rubs the woman's hands, "and it would have been too late." {partner.He} is not angry. But you will remember that minute.""","guest",people=b("partner",6),xp=10),("PER",12)),
 c("Put out the bowl of porridge first, as you promised","do",o("""You suddenly remember what night it is. You take the last butter and put it in a bowl of porridge, and open the door just enough to set it down in the snow. Your aunt looks at you as if you had lost your mind.

The wind stops. It stops at once, as if somebody had closed a door. In the silence you can see a woman kneeling at the gate, with a baby in her arms. And you can see footprints, small and bare, that lead from her and all the way up to your doorstep, although nobody is standing there. Somebody has shown her the way. The bowl is already empty.""","guest",people=b("partner",12)+b("bergny",8),flags=["ho_porridge_paid"],xp=35),req={"flags":["ho_hid_porridge"]})),
"guest":st("""Alvild sleeps for a day and a night. When she wakes up, she sits by the fire and looks at her child, who is lying in {partner.name}'s arms. The baby gives a small hiccup, and then another. {partner.name} is singing something, very softly. You did not know that {partner.he} could sing.

"You two ought to have one," says Alvild. She smiles, and then she looks a little frightened. "I am sorry. That was not my business."

Nobody says anything. Your aunt becomes extremely busy with a kettle. {partner.name} looks up from the child, and meets your eyes across the fire. It is not a question that anybody has said out loud before.

Later, when the others are asleep, {partner.name} lies awake beside you. "I have been thinking about it," {partner.he} whispers. "About a child in this house. I do not know if you have. You can say no. You can say later. I just want to know what you are thinking.\"""",
 c("Say: \"I want it too\"","talk",o("""It is quiet for a moment. Then you feel that {partner.he} is shaking, and you think that something is wrong, until you understand that {partner.name} is laughing, silently, with {partner.his} whole body, so as not to wake the others.

"We need more chairs," {partner.he} whispers. "We still have seven," you say. "Seven BIG ones!" shouts your aunt from the other side of the wall. "And go to sleep!" """,flags=["ho_want_child"],people=b("partner",20),season="spring",days=60,xp=20)),
 c("Say that you want it, but that you are afraid","talk",o(""""So am I," says {partner.name} at once. "I am so afraid that I have a stomach ache." You lie there, side by side, and take turns to say what you are afraid of. The list is long. It gets smaller when you say it out loud.

"Shall we do it anyway?" asks {partner.name} at last. You find {partner.his} hand under the blanket. Outside it has begun to drip from the roof. The winter has turned.""",flags=["ho_want_child"],people=b("partner",22),season="spring",days=60,xp=20)),
 c("Say that you do not want children now","talk",o("""{partner.name} is quiet for a while. "Thank you for saying it," {partner.he} says. "I would rather have you and no child, than a child and you being unhappy." {partner.He} pulls the blanket up around your ears. "We have the goat," {partner.he} adds.

You lie there and listen to the storm, which is moving away. The house is not empty. It creaks and breathes and snores, and it smells of ham. If you change your mind one day, you know that you can say it.""",flags=["ho_later_child"],season="spring",days=60,xp=20))),
},[part,berg,P("alvild","Alvild","woman",26,"A neighbour from Birch Farm who lost her house in a fire.","Keep her baby alive.","Says things before she has thought about them.","a4_3")],pic="p1_1",flags=["ho_married"],time=["evening"],needs_season="winter"))
A[-1]["steps"]["guest"]["alt"]=[{"flag":"ho_expecting",**st("""Alvild sleeps for a day and a night. When she wakes up, she sits by the fire and looks at her child, who is lying in {partner.name}'s arms. {partner.name} is holding it very carefully, and moving {partner.his} lips. {partner.He} is counting its fingers.

"You are practising," says Alvild. She looks at {partner.name}, and then at you, and then a smile spreads over her tired face. "Oh," she says. "You two are having one."

"Before you know it," says your aunt before anybody else has time to answer. "I have already told everybody."

Later, when the others are asleep, {partner.name} lies awake beside you. "That one was so small," {partner.he} whispers. "I was afraid of breaking it. How does one dare?\"""",
 c("Say that you are afraid too","talk",o("""You lie there side by side, and take turns to say what you are afraid of. The list is long. It gets smaller when you say it out loud.

"We have your aunt, at least," says {partner.name}. "I HEARD THAT," says your aunt from the other side of the wall. Outside it has begun to drip from the roof. The winter has turned.""",people=b("partner",18),flags=["ho_want_child","ho_winter_done"],season="spring",days=60,xp=20)),
 c("Put {partner.his} hand in yours, and say that you will learn it together","do",o("""{partner.He} squeezes your hand hard. "Together," says {partner.name}. It is quiet for a while. "Can the goat be allowed to help?" {partner.he} asks. "No," you say.

You can feel in the dark that {partner.he} is smiling. The storm is moving away, and when you wake up, there is water dripping from the roof, and the first bird is singing.""",people=b("partner",20),flags=["ho_want_child","ho_winter_done"],season="spring",days=60,xp=20)))},{"flag":"ho_toste_yes",**st("""Alvild sleeps for a day and a night. When she wakes up, she sits by the fire and looks at her child, who is lying in Toste's arms. He is singing to it. He has sung the same verse eleven times, because the child has the hiccups, and laughs at the end of it every time.

"He has done this before," says Alvild.

"Never," says Toste. He does not take his eyes off the little face. "I am only making it up as I go along."

Later, when the others are asleep, he lies awake beside you. You can hear it by his breathing. "She held on to my finger," he whispers at last. "With her whole hand. It only reached halfway around." He is quiet for a while. "I have thought that I ought to stop talking about it. You must be tired of hearing it. We have the cradle, and we have time." He turns towards you in the dark. "But I still want it. Do you?\"""",
 c("Say yes, and put your arms around him","talk",o(""""Yes," you say. You feel his whole body let go of something, and he puts his arms around you. For a long time neither of you says anything. Then the baby makes a little noise on the other side of the wall, and you both lift your heads to listen until it is quiet again.

"We need more chairs," he whispers. "We still have seven," you say. "Seven BIG ones!" says your aunt from the other side of the wall. "And go to sleep!" """,None,people=b("partner",22),season="spring",days=60,xp=20)),
 c("Tell him that he will be a wonderful father","talk",o("""He does not answer. You think that he has fallen asleep, until you feel that your shoulder is wet. "Nobody has ever said that about me," he says at last. "They say that I sing well. They say that I ought to eat more."

He puts his hand on your stomach, very lightly, as if he was knocking on a door. "I will learn all of it," he says. "I will learn the thing with the braids, too." Outside it has begun to drip from the roof. The winter has turned.""",None,people=b("partner",25),season="spring",days=60,xp=20)))}]
g=A[-1]["steps"]["guest"]["text"]; g2=g.replace('"You two ought to have one," says Alvild.','"It is a good house for children, this one," says Alvild. "You two ought to have one more."').replace('About a child in this house','About one more child in this house'); assert g2.count("one more")==2
A[-1]["steps"]["guest"]["alt"].append({"kids":1,"text":g2})
for h in A[-1]["steps"]["guest"]["alt"][1]["choices"]: h["win"]["effects"].setdefault("flags",[]).append("ho_winter_done")
A[-1]["steps"]["storm"].update(fx="fire",day=False,extra=[{"flag":"ho_with_rurik","text":"Little Tora is safe at her grandmother's house tonight."},{"flag":"ho_leif_home","text":"Leif is asleep under the bench, with the goat as a pillow."}]); A[-1]["steps"]["guest"].update(fx="fire",day=False)
NAMES=[("Asa","girl","after the woman who opened her door to nine children"),("Eirik","boy","a strong old name, and one that was missed"),("Signy","girl","after somebody who laughed like a goose")]
def named(n,g,t,**x): return o(t,"after",child={"name":n,"gender":g},**x)
A.append(S("ho_child","The Eighth Chair","It is time to talk about the child","talk","home",{
"mother":st("""It is a {season} night when the pains begin. They begin in the middle of a quarrel about where the cradle is going to stand. "By the wall," you say. Then you have to hold on to the table. "By the wall is fine," says {partner.name}, quite white in the face.

After that everything goes quickly, and also terribly slowly. Your aunt throws all the men out of the house. Oddveig comes, with her sleeves rolled up and a face that nobody argues with. She opens every knot and every lock in the house, so that nothing will hold the child back.

The night goes on for ever. Outside you can hear {partner.name}, who is chopping wood. {partner.He} has been chopping wood since sunset. Then Oddveig's face changes. "It is lying the wrong way," she says to your aunt, in a low voice, but you hear it. She takes your face between her hard, old hands. "Listen to me," she says. "I have done this sixty times. But now you have to help me.\"""",
 c("Breathe, and trust Oddveig's hands","do",o("""You breathe when she says breathe. You wait when everything in you is screaming that you cannot wait. You feel the old hands turn something, slowly, slowly, like a key in a lock.

"Now," says Oddveig. And then there is a sound in the room that was not there before. It is small and hoarse and extremely angry. Outside, the axe has stopped. "Come in, you fool!" shouts your aunt, crying. "Come in and see!" ""","name",people=b("partner",20)+b("oddveig",20),xp=40),
 o("""You breathe, but the pain is stronger than you are. You hear yourself shout. You hear Oddveig swear at Freyja, by name. Then everything goes far away, and somebody is holding your hand. It is {partner.name}. {partner.He} has pushed the door open, although Bergny was leaning against it.

"I am here," says {partner.he}. "Stay with me. Please." And you stay. A moment later somebody small screams louder than all of you together.""","name",hp=-4,people=b("partner",26)+b("oddveig",15),xp=30),("CON",12)),
 c("Think of the voice from the mound, and ask it for help","adv",o("""Somebody is singing. You do not know the song, and nobody else seems to hear it. It comes from the corner, where it is dark. You remember what she said. Do not turn around. You do not turn around. A hand as cool as a stone in the shade is laid upon your forehead, and all the pain sinks away, as when the tide goes out.

"It has turned," says Oddveig, surprised. "By itself." The child is born before the song is over. On the edge of the bed lies a small, blue ribbon that nobody in the house has ever seen before.""","name",people=b("partner",20),flags=["ho_hid_song"],xp=40),req={"flags":["ho_hid_porridge"]})),
"father":st("""It is a {season} night when {partner.name}'s pains begin. They begin in the middle of a quarrel about where the cradle is going to stand. "By the wall," you say. "By the window," says {partner.name}, and then {partner.he} takes hold of your arm so hard that you get marks from all five fingers.

Your aunt throws you out. That is the custom. Oddveig comes, with her sleeves rolled up and a face that nobody argues with. "Go and chop some wood," she says to you and shuts the door.

You chop wood. You chop all the wood you have. Then you start on the fence. The night goes on for ever, and every time you hear {partner.him} scream, you hit your own thumb. And then it becomes quiet in there. Completely quiet. That is much worse. Through the wall you hear Oddveig say to your aunt, in a low voice: "It is lying the wrong way.\"""",
 c("Go in, whatever the custom says","do",o("""You put down the axe and walk in. "Out!" says your aunt. "No," you say, and sit down behind {partner.name}, and hold {partner.him} up with your whole body. {partner.He} is wet and cold and leans {partner.his} head back against your neck. "Good," {partner.he} whispers. "Stay."

You breathe together, all three of you, all four of you. Oddveig works with closed eyes. Then she says "Now," and then there is a sound in the room that was not there before. It is small and hoarse and extremely angry.""","name",people=b("partner",26),xp=40),
 o("""You put down the axe and walk in. You see the blood, and then you see the floor, from very close. When you wake up, you are lying beside the bed, and {partner.name} is looking down at you.

"Did you die?" {partner.he} asks. "No," you say. "Good," {partner.he} says, "because I am doing all the work here." And then {partner.he} takes your hand and squeezes it, and screams, and then somebody else is screaming too, somebody very small.""","name",hp=-1,people=b("partner",22),xp=30),("WIS",12)),
 c("Shout through the wall, so that {partner.he} can hear you","talk",o("""You put your mouth against the wall. "I am here!" you shout. "It can stand by the window!" There is a small pause. "WHAT?" shouts {partner.name}. "THE CRADLE! IT CAN STAND BY THE WINDOW!" And then you hear something you had not expected. {partner.He} is laughing. In the middle of everything, {partner.he} is laughing.

"Do that again," you hear Oddveig say. "That turned it." So you stand there in the dark, shouting everything stupid you can think of through a wall, until a tiny, furious voice answers you.""","name",people=b("partner",28),xp=40)),),
"foster":st("""There are many ways for a child to come to a house. In Alder Bay it is an old custom to foster: to take a child into your home and raise it as your own. A foster child belongs to you before the law and the gods, once it has sat upon your knee in front of witnesses.

One morning a messenger comes from Birch Farm. It is about Alvild, the woman from the storm. She got a fever, and it took her in three days. On the last day she said only one thing, again and again. She said the names of the two of you.

The messenger opens his cloak. There is the child, the one with the hiccups. It has grown. It looks at you with big, serious eyes, and then at {partner.name}, and then it stretches out its arms, as if it had been waiting a long time and thought that you were rather late.

"There is an uncle too," says the messenger uneasily. "He says that he will take it, if there is silver in it.\"""",
 c("Take the child in your arms, and say that it is home","talk",o("""You do not think. You reach out your arms, and there it is, warm and heavy, with a fist in your hair. {partner.name} puts {partner.his} arms around you both. None of you can say anything.

"Tell the uncle," says your aunt to the messenger, and she has picked up the frying pan, "that he is very welcome to come here and discuss the matter with me." He never comes.""","name",people=b("partner",26)+b("bergny",15),xp=40)),
 c("Ask for the law's word, so that nobody can take the child away later","exp",o("""You send for the goði and six witnesses, before the messenger has finished his ale. The uncle comes too, with a red nose and an open purse. You ask him, in front of everybody, what the child is called. He does not know. You ask him what it likes to eat. "Ale?" he says.

It becomes so quiet that he starts to back towards the door. Then you sit down on the chair in the middle of the room, and {partner.name} puts the child on your knee. "Ours," you both say. Six witnesses nod.""","name",people=b("partner",24),renown=1,xp=45),
 o("""You send for the goði and the witnesses, and the uncle comes too. He is good with words. He talks about blood and family for a long time, and you see a few of them begin to nod.

Then the child gets the hiccups. {partner.name} starts to hum, without thinking, the same song as on the night of the storm. The child stops at once and puts its head on {partner.his} shoulder. The goði looks at the uncle, and then he looks at the two of you. "I think that the matter has decided itself," he says.""","name",people=b("partner",24),xp=30),("INT",12))),
"name":st("""It is morning. The house is full of light and of people who are trying to be quiet. The child is lying in your arms, looking at the ceiling as if it wanted to know who had made it.

Now it must have a name. The custom is this: you take the child upon your knee, sprinkle a little water on its forehead, and say the name aloud, so that everybody can hear it. From that moment on it is a person with a family, and nobody can take that away.

{partner.name} is sitting close beside you with dark rings under {partner.his} eyes, and has never looked happier. "You say it," {partner.he} says. "I shall only start to cry."

Your aunt is standing with the bowl of water. She has talked about names for weeks. There was Asa, her father's sister, who took in nine children in this very house. There was Eirik, the shipbuilder's son, whom people still miss. And there was Signy, whose laugh could be heard all across the fjord. Now she does not say a word. Her hands are shaking so much that it is spilling. Everybody looks at you.""",
 *[c(f"\"Your name is {n}.\" A {g}, named {w}","talk",named(n,g,f"""You dip your fingers in the water. "{n}," you say. The child sneezes. Everybody laughs, and then half of them start to cry instead.

"{n}," says your aunt, and tries it out, like the first spoon of a new soup. "{n}. {n}! Put on your shoes! {n}, come in and eat!" She nods, with tears running down her cheeks. "Yes," she says. "That one can be shouted across a field." """,people=b("partner",12)+b("bergny",20),xp=20)) for n,g,w in NAMES]),
"after":st("""That evening the house is quiet again. But it is another kind of quiet. It is the sort that has somebody asleep in it.

You are sitting at the big table. {partner.name} has fallen asleep with {partner.his} cheek on the wood. {child.name} is lying in the cradle, and making small sounds. Your aunt comes in from the woodshed. She is dragging something behind her, and will not let anybody help her.

It is a chair. It is very small. It is made of oak, and somebody has carved a goat on the back of it. "I made it the winter you came to me," says Bergny. "You were so small. Then you grew, and I put it away. I thought that it would never be used again." She sets it down at the table, between the big ones. She takes a step back and looks at it. She moves it a finger's width to the left.

"There," she says.""",
 c("Take your aunt's hand","talk",o("""You take her hand. It is rough and warm, and it smells of soup. "Eight," you say. "Eight," she says. "And I am not going to die, by the way. I have changed my mind. I have too much to do."

Then something walks across the roof. You all look up, even {partner.name}, who has woken up. There is a long, slow, tearing sound. "No," says Bergny. She takes the frying pan down from the wall. "Not tonight." And from the cradle, for the very first time, you hear {child.name} laugh.""",people=b("bergny",25)+b("partner",10),flags=["ho_family"],days=30,xp=40)),
 c("Lift {child.name} out of the cradle, and show {child.him} the whole room","do",o("""You carry {child.him} around, slowly. "This is the fire," you whisper. "You must not touch it. This is the table. We nearly lost it one morning, because of a goat. This is your chair. This is the door, and it opens for everybody." {child.name} looks at it all, very seriously.

At last you stop in front of {partner.name}, who is snoring with {partner.his} mouth open. "And this," you say, "is the best thing we have." {partner.name} opens one eye. "I heard that," {partner.he} says.""",people=b("partner",25)+b("bergny",10),flags=["ho_family"],days=30,xp=40))),
},[part,berg,odd,{"id":"child"}],start_by="hero",pic="p1_1",who="bergny",flags=["ho_winter_done","ho_want_child"]))
for k in("mother","father"): A[-1]["steps"][k].update(fx="fire",day=False)
A[-1]["steps"]["after"]["alt"]=[{"flag":"ho_toste_child",**st("""That evening the house is quiet again. But it is another kind of quiet. It is the sort that has somebody asleep in it.

Toste has not put {child.name} down since this morning. He walks back and forth across the floor and shows {child.him} everything: the fire, the table, the beam that one must watch out for. Now he has stopped. He is standing by the window hatch with the child against his shoulder, and he is quite still.

"I have sung for kings," he says without turning around. "I have been given gold rings and a horse. I have never owned anything I could not leave behind in the morning." His voice breaks a little. "And now I have been given this. {child.He} has got your eyes. And look." He turns {child.name} carefully towards the light. "It is my nose. The way it was before somebody broke it. I had forgotten what it looked like."

Your aunt comes in from the woodshed, dragging a very small chair made of oak. There is a goat carved on the back of it. "I made it the winter you came to me," she tells you. She sets it down at the table, between the big ones. "There," she says. "Eight.\"""",
 c("Put your arms around them both","do",o("""You put your arms around them from behind, and there you stand, all three of you, swaying a little, although there is no music. Toste leans his head back against yours. "I am not going to walk on," he says, so low that only you and {child.name} can hear it.

Then something walks across the roof. There is a long, slow, tearing sound. "No," says Bergny. She takes the frying pan down from the wall. "Not tonight." And from Toste's shoulder, for the very first time, you hear {child.name} laugh. Toste looks as if somebody has given him the moon.""",None,people=b("partner",30)+b("bergny",20),flags=["ho_family"],days=30,xp=40)),
 c("Ask him to sing something for the child","talk",o("""He sings it, very softly, with his lips against the child's hair. It is about a light in a window, and about a traveller who always walks past it. But there is a new verse at the end. In that one somebody opens the door from the inside, and says: "There you are. The food is getting cold."

Bergny stands with her back to you and does something with the kettle for a very long time. When the song is over, {child.name} is asleep. So is Toste, standing up. You lead them both to bed.""",None,people=b("partner",30)+b("bergny",15),flags=["ho_family"],days=30,xp=40)))}]
for h in A[-1]["steps"]["after"]["alt"][0]["choices"]: h["win"]["effects"]["flags"].append("ho_child_done")
A[-1]["steps"]["after"].update(fx="fire",day=False,extra=[{"flag":"ho_with_rurik","text":"Tora has fallen asleep beside the cradle. She has promised to guard it."},{"flag":"ho_leif_home","text":"Leif is standing by the cradle. He has stacked the firewood twice today, out of pure excitement."}]); A[-1]["season_set"]="autumn"
toste=P("toste","Toste Fjallsmed","man","ancient","Wandering singer from the old Swedish lands in the east.","Something that is truly his own, and somebody to sing for.","Hides when he should speak.","a2_4"); toste["being"]="enigma"; del toste["pic"]
A.append(S("ho_toste_wish","What Toste Has Been Carving","Toste is hiding something behind his back","talk","home",{
"cradle":st("""You have not been married for long. When you come home this evening, Toste is standing in the middle of the floor with both hands behind his back. There are wood chips in his beard.

"It is a bread trough," he says, before you have asked about anything.

It is not a bread trough. It is too long for that, and it rocks. He sees that you see it. Slowly he puts it down on the floor between you. It is a cradle of light birch wood. Along the edge he has carved a row of small animals, and all of them are holding hands. One of them is a goat.

"I started on it the night after the wedding," he says. "I could not sleep. I have never wanted this before. I did not think that it was for me. I have walked past so many houses with a light in the window and children who laugh, and I have always walked on." He looks down at his hands. "And then you came. You did not even try to change anything. You only looked at me as if I was somebody who could stay. It is not that I want just any child. It is you. I love you so much that there is not room for all of it in the two of us. I would like there to be somebody who is a little bit of you and a little bit of me. A child of our own blood, with your eyes and, if we are lucky, somebody else's nose."

He gives the cradle a small push with his foot. It rocks without a sound. "You do not have to say anything today," he says. "It can also hold bread.\"""",
 c("Kiss him, and say that you want a child with him","talk",o("""You step over the cradle and kiss him. He forgets to close his eyes. "Is that a yes?" he asks, when he gets the chance. "Or is it a kind sort of no? I have had both, and in the beginning they are quite alike."

"It is a yes," you say.

He makes a sound that is not a word. Then he lifts you up and spins you around, and he hits his head on the beam so hard that all the pots jump. "That did not hurt," he says, with tears in his eyes. He is laughing, and he does not let go of you.""","night",people=b("toste",20),flags=["ho_want_child","ho_toste_yes"],xp=20)),
 c("Tell him that you want a child too, and ask what he is afraid of","exp",o("""He sits down on the edge of the table. "That I shall be bad at it," he says. "That it will have my nose." He tries to smile, but it does not work. "And that I shall love it so much that I will not know where to put it. I have lost people. You do not get better at that by practising."

You sit down beside him, close, and put your hand in his. After a while he squeezes it. "But I would rather be afraid together with you two than be brave alone," he says quietly. "I noticed that while I was carving the goat." """,'night',people=b("toste",22),flags=["ho_want_child","ho_toste_yes"],xp=25)),
 c("Tell him gently that you want to wait","talk",o("""He nods at once. He does not look away, and he does not stop holding your hand. "Then we wait," he says. "I am quite good at waiting. I have had some practice."

He lifts the cradle up on the table, throws a cloth over it and puts tomorrow's bread in it. "There," he says. "Now I have not even lied to you." In the night you wake up because he is humming in his sleep. It is a song for very small children, and he does not know that he is doing it.""",None,flags=["ho_later_child"],xp=15))),
"night":st("""Your aunt has suddenly remembered that she has to sleep over at Oddveig's tonight. She says so very loudly, and she takes both the goat and the frying pan with her. The door shuts. It becomes quiet.

Toste puts more wood on the fire, although it does not need any. He straightens the blanket on the bed. He straightens it once more. "I have stood in front of two hundred people with a wooden hand on a stick," he says with his back to you, "and I have never been as nervous as this."

You laugh, and then he turns around, and he laughs too. His eyes are grey-green in the daytime, but the firelight makes them light brown. He comes over to you and takes your face between his hands, as carefully as if you were something he had just finished carving. His thumbs are rough. You can feel his heart, and it is beating every bit as fast as yours.

"There is no hurry," he whispers. "We have the whole night. What would you like?\"""",
 c("Pull him down on the bed with you","do",o("""You take hold of his shirt and pull. He falls over the edge of the bed with a surprised sound, and then he is there, warm and heavy, and laughing against your neck. After that neither of you is nervous any more.

Much later you lie with your head on his chest. He is drawing small animals on your back with one finger. "That was the goat," he says softly.""",None,intimacy="toste",people=b("toste",25),xp=20)),
 c("Say yes to the night, but ask him to sing for you first","talk",o("""He sits down behind you and puts his arms around you. He sings so softly that you feel it more than you hear it, through his chest and into your back. He has made the song himself. It is about a light in a window, and somebody who does not walk on this time.

He never gets to the last verse, because you have turned around and kissed him.

"How did the song end?" you ask in the dark, much later. "Like this," says Toste, and pulls the blanket up over you both.""",None,intimacy="toste",people=b("toste",28),xp=20)),
 c("Fall asleep in his arms, and let the rest come another night","talk",o("""You lie down close to him with your nose against his neck. He smells of wood and smoke. "This is also a very good evening," he says. He pulls the blanket up around you, and tucks it in at the back, where you always get cold.

You are nearly asleep when you hear him whisper something. He is not talking to you. He is talking to the cradle. "We are not in a hurry," he tells it. "But you are welcome." """,None,people=b("toste",22),xp=15))),
},[toste,berg],pic="p1_1",who="toste",flags=["ho_married","ho_spouse_toste"],not_flags=["ho_family","ho_want_child","ho_cradle"],time=["evening"],adult=True))
q=A[-1]["steps"]["cradle"]; own="I would like there to be somebody who is a little bit of you and a little bit of me. A child of our own blood, with your eyes and, if we are lucky, somebody else's nose."; assert own in q["text"]
q["alt"]=[{"flag":"ho_two_alike","text":q["text"].replace(own,"There are children out there who have nobody. I would like one of them to have some of it.")}]
A[-1]["steps"]["night"]["extra"]=[{"flag":"ho_leif_home","text":"Leif is spending the night at the smith's house. He has been looking forward to it all week.","after":"both the goat and the frying pan with her."},{"kids":1,"text":"The rest of the household has gone ahead, wrapped in blankets.","after":"both the goat and the frying pan with her."}]
for x in A[-1]["steps"].values(): x.update(fx="fire",day=False)
A.append(S("ho_changed_mind","Another Word About It","Tell {partner.name} that you have thought about a child","talk","home",{
"say":st("""{partner.name} is sitting on the doorstep, mending a basket. The sun is shining, and the goat is standing on the neighbour's roof for a change. You sit down. You have thought about something for a long time, and now you do not know how to begin.

"You are breathing strangely," says {partner.name} without looking up. "Either you have broken something, or you want to say something.\"""",
 c("Say that you would like to have a child now","talk",o("""The basket rolls down the steps and all the way to the gate. {partner.name} does not run after it. "Now?" {partner.he} says. "I mean, not now. But now?" "Now," you say.

{partner.He} takes your face in both hands and kisses you, on the forehead, on the nose, everywhere. Inside the house, somebody who has been standing with her ear against the door drops a whole pile of bowls.""",flags=["ho_want_child"],people=b("partner",20)+b("bergny",10),xp=15)),
 c("Say that you have broken a bowl","talk",o(""""Which one?" says {partner.name}. "The ugly one," you say. "Good," says {partner.he}. You sit there in the sun and hold the basket together while {partner.he} ties the knots. {partner.He} looks at you from the side for a while, but does not ask. You can say it another day.""",again=1,people=b("partner",5)))),
},[part,berg],pic="p1_2",flags=["ho_later_child"],not_flags=["ho_want_child"]))
A.append(S("ho_home_eve","An Evening at Home","Spend the evening at home with {partner.name}","talk","home",{
"e1":st("""The rain is falling on the roof, and for once nothing is leaking. {partner.name} is lying with {partner.his} head in your lap and is looking up at the ceiling. "Tell me something," {partner.he} says. "What was the first thing you thought when you met me?\"""",
 c("Tell the truth","talk",o("""You tell {partner.him}. {partner.name} covers {partner.his} face with both hands. "No," {partner.he} says between {partner.his} fingers. "Did I really look like that?" "Yes," you say. "And you still came back?" "The next day," you say.

{partner.He} is quiet for a while. Then {partner.he} tells you what {partner.he} thought about you. It is your turn to cover your face.""",people=b("partner",8),xp=5)),
 c("Pull {partner.him} up on the floor and dance","do",o("""There is no music, so you hum, both of you, two different songs. You dance around the table, past the fire and over the goat, which has moved in without asking.

"What are you two doing in there?" calls your aunt. "Nothing!" you shout at the same time, and then {partner.name} laughs so much that you have to hold {partner.him} up.""",people=b("partner",9),hp=1)),
 c("Go to bed early, and not to sleep","talk",o(""""It is still light outside," says {partner.name}. "Yes," you say. {partner.He} looks at you, and then {partner.he} gets up very quickly and hangs a blanket in front of the bed.

Much later you lie close together under the blanket. "We ought to go to bed early more often," says {partner.name} into your hair. Outside, the goat walks across the roof, and neither of you gets up to look.""",people=b("partner",10),intimacy="partner",away=1,xp=5)),
),
"e2":st("""{partner.name} comes in, soaked to the skin, and slams the door. "I have quarrelled with the neighbour about the goat," {partner.he} says. "I called him something. I think I may have called him the goat." {partner.He} looks tired and unhappy. "Tomorrow I must go over there and say that I am sorry.\"""",
 c("Offer to go with {partner.him}","talk",o(""""Would you?" says {partner.name}. All the anger runs out of {partner.him} together with the rain water. You hang the wet clothes over the fire, and practise. You are the neighbour. You are very difficult. After the fourth try {partner.name} is laughing so hard that {partner.he} cannot say sorry at all.""",people=b("partner",10),xp=5)),
 c("Warm some ale, and just listen","do",o("""You put a cup in {partner.his} hands and say nothing. {partner.name} talks about the neighbour, and then about the day, and then about something that happened a long time ago, which was perhaps what it was really about.

When the cup is empty, {partner.he} leans {partner.his} head on your shoulder. "How did you know?" {partner.he} asks. You did not. You were only lucky, and you keep that to yourself.""",people=b("partner",11),xp=5)),
 c("Go to bed early, and not to sleep","talk",o("""You kiss {partner.him}, and {partner.name} stops talking about the neighbour in the middle of a word. The wet clothes are left on a chair by the fire.

In the morning {partner.he} lies with {partner.his} arm over {partner.his} eyes. "I still have to say sorry to the neighbour," says {partner.he} in a very small voice. Outside, the goat is eating the neighbour's fence.""",people=b("partner",10),intimacy="partner",away=1,xp=5)),
)
},[part,berg],start=["e1","e2"],pic="p1_1",who="partner",flags=["ho_married"],time=["evening"],repeat=True,adult=True))
for s in A[-1]["steps"].values(): s["fx"]="fire"
A.append(S("ho_aunt","A Bowl of Soup with Bergny","Eat with your aunt and hear the news","talk","home",{
"s1":st("""Bergny puts a bowl of soup in front of you before you have got your shoes off. "You look like something that the sea has left behind," she says. "Eat. Then tell me who you have talked to today.\"""",
 c("Tell her about your day","talk",o("""You tell her everything, and she comments on it, with the spoon in her hand. She has an opinion about every single person in the village, and about most of the animals.

When you get up, you feel rested, and a good deal wiser about other people's cousins.""",hp=5,people=b("bergny",4))),
 c("Ask her about when she was young","talk",o("""She tells you about a summer when she was nineteen, about a boat, and about a boy with red hair who could walk on his hands. "What happened to him?" you ask. "He walked off a pier," says Bergny. She smiles down into her soup. "He came up again. But by then I was laughing too much." """,hp=5,people=b("bergny",6))))
},[berg],pic="p1_1",who="bergny",flags=["ho_start_done"],time=["evening"],repeat=True))

# ================================================================ villagers, talks and the camp by the hearth
yusuf=P("yusuf","Yusuf Longroad","man",41,"Innkeeper. Came north with a load of spices from the lands beyond Miklagard, and stayed because of the cook.","Run the best alehouse north of the sea.","Counts everything twice.","a5_4")
alva=P("alva","Alva","woman",24,"Barmaid in the hall. Carries nine cups at once and forgets nothing.","See something other than the inside of a cup.","Cannot keep a straight face.","a9_3")
grel=P("grelod","Grelod Greenhand","woman",48,"Sells cabbage, onions and peas from her own farm.","Win one argument against the goat.","Talks to her vegetables.","a4_2")
njal=P("njal","Njal Herringbeard","man",68,"Sells fish by the harbour. Sees everything that happens at night.","Catch the big one that got away.","The big one grows every time he tells about it.","a5_1")
hroar=P("hroar","Hroar Blacktongue","man",46,"The smith. Swears at iron and is kind to people.","Teach his son the trade.","Shouts first and thinks afterwards.","a1_1")
ubbe=P("ubbe","Ubbe","man",20,"The smith's son. Strong, kind and terribly clumsy.","Do one thing right while somebody is looking.","Runs away when he blushes.","a4_4")
thor=P("thorolf","Thorolf Greycloak","man",70,"The goði. Leads the offerings to the gods in the grove.","Understand one single sign before he dies.","Falls asleep during his own speeches.","a3_2")
def T(id,t,text,again=0,n=None,fx=None): return {"id":id,"t":t,"text":text.strip(),"repeat":bool(again),"needs":n or {},"effects":fx or {}}
def G(text,**n): return {"text":text.strip(),"needs":n}
def W_(at,part=None,**n): return {"at":at,"part":part,"needs":n}
kiss=["ta_first_kiss"]
TK={}
TK["yusuf"]={"p":yusuf,"where":[W_("hall")],"greet":[
 G("Yusuf is counting barrels. He counts them, looks unhappy and counts them again. \"Seven,\" he says to you. \"Yesterday there were eight. A barrel does not go for a walk.\"",not_flags=["q_barrel"]),
 G("Yusuf is standing behind the long table, rubbing a cup that is already clean. \"No news of my barrel?\" he asks. \"I am not worried. I have only been awake since midnight.\"",flags=["q_barrel"],not_flags=["ho_barrel_done"]),
 G("Yusuf lights up when he sees you. \"The house's friend!\" he calls. \"Eight barrels! I have counted them three times today, purely for pleasure.\"",flags=["ho_barrel_done"]),
 G("The hall is full tonight, and Yusuf is everywhere at once. He puts a cup in front of you before you have sat down. \"Talk quickly,\" he says. \"I have forty thirsty people and only two hands.\"",part="evening",flags=["ho_barrel_done"])],
 "more":"Yusuf fills a cup for the next guest without spilling a drop. \"Was there anything else?\"","topics":[
 T("yu1","Ask about the missing barrel","\"It was the good ale,\" says Yusuf and lowers his voice. \"The one for the spring feast. At sunset it stood by the back door. At sunrise there was only a wet ring on the ground. I do not want to accuse anybody. But a barrel is heavy. Somebody strong has been here.\"\n\nHe leans over the table. \"Will you ask around? Old Njal by the harbour never sleeps. And talk to Alva. She sees more than she tells me. If you find it, there will always be a bowl of hot soup for you in this house, and you will never pay for it.\"",n={"not_flags":["q_barrel"]},fx={"flags":["q_barrel"],"people":b("yusuf",5),"xp":10}),
 T("yu2","Ask how he ended up in Alder Bay","\"I was only going to stay for one night,\" says Yusuf. \"I had pepper, silk and cinnamon from beyond Miklagard, and I was on my way home. Then I tasted the cook's fish soup. It was the worst soup I had ever eaten.\" He puts a hand on his heart. \"I could not leave those poor people alone with it.\"\n\n\"So I went into the kitchen, and showed her what pepper is. That was nine winters ago. She still says that she does not like it. She uses half a sack a year.\"",fx={"people":b("yusuf",6)}),
 T("yu3","Buy a hot meal (2 silver)","He puts down a bowl that smells of pepper and butter, and stands there until you have tasted it. \"Well?\" You cannot answer. Your mouth is full. \"That is the best answer,\" says Yusuf, and he goes away very pleased.",again=1,n={"silver":2,"not_flags":["ho_barrel_done"]},fx={"silver":-2,"hp":5}),
 T("yu4","Eat for free, as he promised","\"Sit, sit!\" says Yusuf. He gives you the corner seat by the fire and the biggest bowl. When you try to pay, he looks at the silver as if you had put a frog on the table.",again=1,n={"flags":["ho_barrel_done"]},fx={"hp":5}),
 T("yu5","Buy food to take home (2 silver)","Yusuf wraps bread, cheese and a piece of smoked lamb in a cloth. He looks at it, thinks and puts in an onion. \"For health,\" he says.",again=1,n={"silver":2},fx={"silver":-2,"food":3}),
 T("yu6","Ask him about Toste","\"Him?\" says Yusuf. \"He pays with songs, and he washes his own bowl. I have had jarls here who did not wash themselves.\" He thinks for a moment. \"But here is a strange thing. My grandfather used to tell me about a singer from the north, who came to Baghdad with the fur traders. He had a crooked nose, and he made the guards at the gate laugh until they let him in for free.\"\n\nHe shrugs. \"There must be many crooked noses in the north.\"",n={"flags":["ta_first_bench_done"]},fx={"people":b("yusuf",4),"xp":5}),
 T("yu7","Tell him that you are getting married","Yusuf drops the cup. It is the first time that anybody in Alder Bay has seen it happen. \"Here!\" he says. \"It has to be here! I will do the lamb with cinnamon. No, wait, half of them will think that it is poison. I will do it anyway!\" He has already started to count on his fingers.",n={"flags":["ho_engaged"],"not_flags":["ho_married"]},fx={"people":b("yusuf",8)}),
 T("yu8","Tell him about the child","\"What is the name?\" he asks. You tell him. He says it slowly, as if he was tasting it. Then he goes into the back room, and is gone for a long time. When he comes out, his eyes are red, and he gives you a tiny cup made of silver.\n\n\"My mother gave me one like it,\" he says. \"I have been carrying this one with me for twenty years. I thought that I was going to need it myself. But it ought to be used.\"",n={"flags":["ho_family"]},fx={"people":b("yusuf",12),"gear_add":["A tiny silver cup, from Yusuf"]})]}
TK["alva"]={"p":alva,"where":[W_("hall")],"greet":[
 G("Alva comes past with nine cups in her hands and one on her head. \"Do not make me laugh,\" she says. \"I beg you.\" You have not said anything yet. She is already starting to shake."),
 G("Alva is sitting on an empty barrel with her shoes off. When she sees you, she moves over to make room. \"Quick,\" she says, \"before Yusuf sees that I am sitting.\"",bond={"alva":10}),
 G("Alva has a flower behind her ear. It is a bit crushed, as if somebody has sat on it first. She touches it all the time, to feel if it is still there. \"Hello, you,\" she says, and smiles from ear to ear.",flags=["ho_ubbe_told"])],
 "more":"Alva wipes the table with her sleeve. \"Anything more? I have got until that man over there wakes up.\"","topics":[
 T("al1","Ask if she knows anything about the barrel","\"I have not touched it,\" she says, very fast. Then she looks over her shoulder. \"But something strange is going on. Every morning there are flowers on the back step. For me, I think. And every time something is broken. On the first day it was the step. On the second day it was the bucket. On the third day the door handle had come off, and was lying next to the flowers, with a small note scratched on a piece of wood: SORRY.\"\n\nShe bites her lip so as not to laugh. \"And the last time, the barrel was gone.\"",n={"flags":["q_barrel"]},fx={"facts":["alva_flowers"],"people":b("alva",5),"xp":10}),
 T("al2","Ask what she would do if she could do anything","\"Go away,\" she says at once. Then she thinks about it. \"No. Go away and come back. I want to see one single place where nobody knows what my father was called. And then I want to come home and brag about it to everybody.\"\n\nShe looks at the door as if there was a road right behind it. \"Ylva has promised to take me with her on her ship one day. She says that somebody has to keep track of the cups.\"",fx={"people":b("alva",7)}),
 T("al3","Ask what people are saying in the hall","\"That Torgrim has bought a new axe and does not know why. That Grelod has declared war on your goat. That Rurik up on the hill can make mittens.\" She lowers her voice. \"And that you walk around and talk to everybody. They like it. They pretend that they do not, but they have started to comb their hair.\"",fx={"people":b("alva",5)}),
 T("al4","Tell her a joke while she is carrying the cups","You tell her the one about the goat and the goði. She holds out for a long time. Then a small sound comes out of her nose, and nine cups go in nine directions. For a moment everybody in the hall is completely silent.\n\n\"WORTH IT!\" shouts Alva from the floor. Yusuf puts your name on a list.",n={"bond":{"alva":10}},fx={"people":b("alva",8)}),
 T("al5","Ask her how things are going with Ubbe","She hides her face in her apron. \"He came to walk with me yesterday. He fell into the well,\" she says. \"I pulled him up. Then I fell in myself. He tried to catch me, and came straight down again. We sat down there and talked for an hour before anybody found us.\" She looks up, quite red. \"It was the best evening of my life.\"",n={"flags":["ho_ubbe_told"]},fx={"people":b("alva",6)}),
 T("al6","Ask her what she thinks of Toste","\"He never lets me carry the heavy things,\" says Alva. \"And he asks what I think of his songs, and then he waits for the answer. Do you know how rare that is?\" She gives you a sharp little look. \"When you come in, he stops playing. Only for one breath. Everybody has noticed it except the two of you.\"",n={"flags":["ta_first_bench_done"],"not_flags":["ta_first_kiss","ho_married","ta_goodbye","ta_m_friendnow","ta_undecided"],"path":"Love"},fx={"people":b("toste",3)})]}
TK["grelod"]={"p":grel,"where":[W_("well","day")],"greet":[
 G("Grelod has put up her stall beside the well: cabbages, onions, peas and leeks in straight rows. There is a big bite missing from the biggest cabbage. \"YOUR goat,\" she says, before you have opened your mouth."),
 G("\"Good morning,\" says Grelod. She is not saying it to you. She is saying it to an onion. Then she sees you. \"He has been a little low lately,\" she explains.",bond={"grelod":8}),
 G("Grelod is wrapped in three shawls, and selling dried peas and sauerkraut from a barrel. \"Buy something,\" she says, \"or stand on that side and keep the wind off me.\"",season="winter")],
 "more":"Grelod turns a cabbage around, so that its good side faces you. \"And what else?\"","topics":[
 T("gr1","Buy vegetables (1 silver)","She chooses them for you herself, with care, and says goodbye to each one. \"Not too much salt on that one,\" she says. \"It is sensitive.\"",again=1,n={"silver":1},fx={"silver":-1,"food":2}),
 T("gr2","Say that you are sorry about the goat","\"Sorry,\" says Grelod. \"She opened the gate. She OPENED it. With her mouth. And then she closed it behind her!\" She leans in close. \"I am not angry,\" she whispers. \"I am frightened.\"\n\nTogether you tie the gate shut with a sailor's knot. When you walk away, you see the goat standing behind the well. She is looking at the knot, and she looks interested.",fx={"people":b("grelod",10)}),
 T("gr3","Ask her what she knows about the people here","\"I know what they eat,\" says Grelod, \"and that is the same thing. Torgrim buys one onion, always one, since the boy drowned. Before that he bought two. Oddveig buys leeks every other day, when the little girl is with her, because the child likes to use them as swords. And Rurik buys nothing at all. He leaves a cheese on my step at night, and thinks that I do not know who it is.\"",fx={"facts":["torgrim_son"],"people":b("grelod",5),"xp":5}),
 T("gr4","Ask her what grows best in this earth","\"Patience,\" says Grelod. Then she gives you a small bag of peas. \"Put these along the south wall,\" she says. \"Talk to them in the morning. You can say what you like, but do not lie. They notice.\"",n={"bond":{"grelod":8}},fx={"people":b("grelod",6),"food":1})]}
TK["njal"]={"p":njal,"where":[W_("harbour")],"greet":[
 G("Old Njal is sitting on an upturned boat, cleaning herring. There are fish scales in his beard. \"Yesterday I had him,\" he says instead of hello. \"The big one. This long.\" He stretches out his arms as far as he can."),
 G("\"This long,\" says Njal when he sees you. He has now got hold of an oar, to be able to show how long it was.",bond={"njal":8}),
 G("Njal is sitting alone with a lantern, looking out over the black water. \"I sleep badly,\" he says. \"But then I see more. Sit down.\"",part="evening")],
 "more":"Njal throws a fish head to the gulls. \"Well?\" he says. \"Ask away. The fish is not going to ask me anything.\"","topics":[
 T("nj1","Buy fish (1 silver)","He gives you three herring, and one that is \"mostly herring\". You decide not to ask.",again=1,n={"silver":1},fx={"silver":-1,"food":2}),
 T("nj2","Ask if he saw anybody with a barrel","\"I saw the barrel,\" says Njal. \"In the middle of the night. It rolled past, down there, all by itself. I thought that now I must stop drinking.\" He scratches his beard. \"But behind the barrel there was a boy, running after it and whispering 'stop, stop, please stop'. It went towards the smithy. There was a crash. And then somebody said a word that I have not heard since I was in the army of the king of the Danes.\"",n={"flags":["q_barrel"]},fx={"facts":["barrel_night"],"people":b("njal",5),"xp":10}),
 T("nj3","Ask him about the big one that got away","\"It has eyes like two moons,\" says Njal. \"It came up beside the boat, and looked at me. For a long, long time. I had the spear in my hand. And I thought: You are old, too. You are only trying to get home.\"\n\nHe looks down at his hands. \"So I put down the spear. But I cannot tell them that in the hall, can I? So I say that it got away.\"",n={"bond":{"njal":4}},fx={"people":b("njal",12),"xp":10}),
 T("nj4","Ask him about Ylva and the sea","\"That girl reads the water better than I do,\" says Njal. \"I have seen her out there in the fog, with a ship that does not exist.\" He winks at you. \"I have not seen anything. If Torgrim asks, I am blind in both eyes.\"",n={"flags":["ho_ylva1_done"]},fx={"people":b("ylva",3)+b("njal",3)}),
 T("nj5","Ask how old Toste really is","Njal goes on cleaning his fish for a while. \"When I was seven, I fell off the pier,\" he says. \"A man jumped in after me. He had a fiddle on his back, and he held it up above the water with one hand and me with the other. He had a crooked nose.\"\n\nHe rinses the knife. \"I asked Toste about it. He said that I must have been a very heavy child, since he could still feel it in his arm. And then he laughed and talked about something else.\"",n={"flags":["ta_ash_tree_done"]},fx={"xp":10,"people":b("njal",4)})]}
TK["hroar"]={"p":hroar,"where":[W_("well","day")],"greet":[
 G("Hroar the smith stands in the open door of the smithy and shouts at a piece of iron. He calls it things that you have never heard before. Then he sees you, and his face becomes quite mild. \"Good day to you, my friend,\" he says."),
 G("There is a loud crash from the smithy. Hroar closes his eyes. \"That was the shelf,\" he says calmly. \"He was going to dust it.\"",bond={"hroar":5})],
 "more":"Hroar lays the hammer over his shoulder. \"What more can I do for you?\"","topics":[
 T("hr1","Ask him about his son","\"Ubbe has got hands like two hams and a heart like a loaf of fresh bread,\" says Hroar. \"He can lift the anvil. The trouble is that he then drops it.\" He looks towards the smithy and lowers his voice, and that is something he almost never does.\n\n\"He does not sleep at night. He comes home at sunrise with flowers in his hair and scratches on his arms. I think that he is either in love or bewitched. I have asked him. He fell off the chair.\"",n={"not_flags":["ho_barrel_done"]},fx={"facts":["ubbe_nights"],"people":b("hroar",6),"xp":5}),
 T("hr2","Ask him to look at your knife (1 silver)","He holds the knife up to the light and swears at it for some time. Then he sharpens it until it can cut a hair that falls on it. \"There,\" he says. \"Now it is a knife. Before, it was a spoon with ideas.\"",n={"silver":1},fx={"silver":-1,"gear_add":["A very sharp knife"],"people":b("hroar",4)}),
 T("hr3","Ask how he learned to swear like that","\"From my mother,\" says Hroar with deep respect. \"She was the smith here before me. She could make a horseshoe turn red without a fire.\"",fx={"people":b("hroar",6)}),
 T("hr4","Thank him for the hammer at the wedding","Hroar pats the hammer in his belt. \"I have hung it over the door,\" he says. \"No, I mean that I am going to. I have to use it first. But after that I shall hang it up.\" He clears his throat. \"Nobody has ever called my hammer holy before. I have stopped swearing at it.\"",n={"flags":["ho_smith_hammer"]},fx={"people":b("hroar",8)})]}
TK["ubbe"]={"p":ubbe,"where":[W_("well")],"greet":[
 G("The smith's son is carrying two buckets of water. When he sees you, he tries to wave. That is how it happens. \"It is all right,\" says Ubbe from the ground. \"I was already wet.\""),
 G("Ubbe is standing behind the smithy, looking at half a barrel. When he hears you, he quickly sits down on it. \"What barrel?\" he says. You have not said anything about a barrel.",flags=["q_barrel"],not_flags=["ho_barrel_done"]),
 G("Ubbe is whistling. He walks straight past a rake without stepping on it. Then he turns around to look at the rake, proudly, and walks into the wall.",flags=["ho_ubbe_told"])],
 "more":"Ubbe wrings the water out of his sleeve. \"Can I help you with something? Something that cannot break?\"","topics":[
 T("ub1","Ask him what he is best at","He thinks for so long that you are starting to worry. \"I can hold things,\" he says at last. \"If somebody else says when I have to let go.\" You ask him to hold your bread while you tie your shoe. He holds it with both hands, as if it was a bird.\n\nWhen you take it back, it is quite whole. He looks at it, and then at you, and grows at least a hand taller.",fx={"people":b("ubbe",10)}),
 T("ub2","Ask him about the flowers in his hair","\"What flowers?\" says Ubbe. He puts his hand to his head and finds one. He looks at it in horror. Then he eats it. \"I was hungry,\" he says with his mouth full. His ears are red as fire.",n={"facts":["ubbe_nights"],"not_flags":["ho_barrel_done"]},fx={"people":b("ubbe",4)}),
 T("ub3","Give him some good advice about Alva","\"Do not give her things,\" you say. \"Things break. Ask her about something, and then listen.\" Ubbe nods, slowly, and moves his lips to remember it. \"Ask,\" he says. \"Listen. And if I fall?\" \"Then laugh,\" you say. \"She is going to do that anyway.\"",n={"flags":["ho_ubbe_told"]},fx={"people":b("ubbe",8)+b("alva",4)})]}
TK["thorolf"]={"p":thor,"where":[W_("grove")],"greet":[
 G("Thorolf the goði is standing under the biggest tree, with his eyes closed and his arms raised. It looks very holy. Then you hear that he is snoring."),
 G("\"Ah,\" says Thorolf. \"I dreamed that you were coming. Or perhaps I dreamed of a horse. It was somebody with a kind face.\"",bond={"thorolf":5})],
 "more":"The goði strokes his beard and finds a leaf in it. He looks at it for a long time, in case it means something.","topics":[
 T("th1","Ask what one has to know before a wedding","\"There are three things,\" says Thorolf. \"First, there is the race. Do not wear new shoes. Then there is the hammer, which is laid in the lap, so that Thor will protect the home. I look after it myself, so nothing can go wrong there.\" He pats his pocket. He pats his other pocket.\n\n\"And the third thing?\" you ask. \"Eat something first,\" says the goði. \"I always speak for longer than I had planned.\"",n={"not_flags":["ho_wedding_done"]},fx={"people":b("thorolf",5),"xp":5}),
 T("th2","Ask him if the gods answer","He sits down on a root and becomes serious. \"I have asked them something every day for forty years,\" he says. \"Once a raven came. It stole my bread.\" He smiles. \"I have thought about it a lot. I was a proud man, and I was fat. Perhaps that was the answer.\"",fx={"people":b("thorolf",8)}),
 T("th3","Lay down some food for the gods (1 food)","You lay the bread at the foot of the tree. Thorolf says some old words over it. The wind goes through the leaves, all at once, although it is quite still everywhere else.\n\n\"Oh,\" says the goði in a small voice. He looks forty years younger. \"Did you hear that?\"",n={"food":1},fx={"food":-1,"people":b("thorolf",8),"xp":15})]}
TK["bergny"]={"p":berg,"where":[W_("home")],"greet":[
 G("Your aunt is stirring the soup. \"Wipe your feet,\" she says without turning around."),
 G("Your aunt is humming while she kneads the dough. When she sees you, she stops at once and tries to look strict.",bond={"bergny":25}),
 G("Your aunt is sewing something white. She hides it behind her back when you come in. \"It is a sack,\" she says. It has lace on it.",flags=["ho_engaged"],not_flags=["ho_married"]),
 G("Your aunt is rocking the cradle with one foot and stirring the soup with her hand. She has never looked happier. \"Sssh,\" she says to you. You were not making any noise.",flags=["ho_family"])],
 "more":"Bergny tastes the soup, and puts in more salt. \"Go on. I can listen and cook at the same time.\"","topics":[
 T("be1","Ask her for advice about love","\"Look at how they treat somebody they do not need anything from,\" says Bergny. \"A thrall. A dog. An old woman who walks slowly. Everybody is nice to the one they want.\" She points at you with the spoon. \"And never marry anybody who does not laugh when they fall over.\"",fx={"people":b("bergny",5)}),
 T("be2","Ask her what she thinks of Ylva","\"She is like a storm with an axe,\" says Bergny. \"I like her. She will be away half of the year, and when she is at home, there will be tar on my tablecloth.\" She stirs for a while. \"But she would swim home to you. That kind does.\"",n={"flags":["ho_ylva1_done"]},fx={"people":b("bergny",3)}),
 T("be3","Ask her what she thinks of Rurik","\"People are afraid of him,\" says Bergny. \"I was, too. Then I met him in the forest one day. He was carrying a fox with a broken leg, and he was telling it off for not looking where it was going.\" She smiles down into the pot. \"He is good. But he does not know it, and you will have to tell him every day.\"",n={"flags":["ho_rurik1_done"]},fx={"people":b("bergny",3)}),
 T("be4","Ask her what she thinks of Toste","Your aunt puts down the spoon. That does not happen often. \"He has mended my gate, my stool and my best pot,\" she says. \"I have looked for something wrong with him ever since he came here. All I can find is that he looks so sad when he thinks that nobody is watching. And that he stops looking like that when you walk in.\"\n\nShe picks up the spoon again. \"And that nose,\" she adds.",n={"flags":["ta_cap_done"],"not_flags":["ta_keep_away"],"path":"Love"},fx={"people":b("bergny",3)+b("toste",2)}),
 T("be5","Ask her who used to sit on the eight chairs","She points with the spoon, one chair at a time. Her father, her mother, two brothers, aunt Asa, and a hired man who was called Bjorn and ate like three. \"That one was your mother's,\" she says. \"She used to rock on it. I told her a thousand times not to. Look at the marks on the floor.\"\n\nYou look. There are two small, deep dents. Your aunt has scrubbed that floor every week for more than twenty years, and she has scrubbed around them.",n={"bond":{"bergny":20}},fx={"people":b("bergny",12),"xp":10})]}
TK["drifa"]={"p":drifa,"where":[W_("hall","evening",flags=["ho_drifa_done"]),W_("home","evening",bond={"drifa":15})],"greet":[
 G("Drifa is tightening the skin on her drum. She gives it a small knock and listens. \"Dead cow,\" she says. \"But a happy one.\""),
 G("Drifa has come by with her drum on her back. She sits down by your fire as if she had always sat there, and puts her bare feet close to the flames.",at="home")],
 "more":"Drifa drums a little with two fingers, as if she was thinking out loud.","topics":[
 T("dr1","Ask how much silver she still needs","\"Eleven pieces,\" she says at once. \"Yesterday it was twelve. I have a hole in the wall that nobody knows about. Except you, now.\" She looks at you sharply, and then she breathes out. \"It feels good to tell somebody. I have counted it alone for six years.\"",fx={"people":b("drifa",10)}),
 T("dr2","Give her 3 silver","She looks at the silver in your hand and does not take it. \"I do not want to be bought free,\" she says. \"I want to buy myself.\" You think about it. \"Then play for me,\" you say. \"I am paying for a whole evening.\"\n\nA smile spreads slowly over her face. And then she plays, just for you, until the roof is dancing. \"Eight,\" she says when she is done, and closes her hand around the silver.",n={"silver":3,"heard":["dr1"]},fx={"silver":-3,"people":b("drifa",20),"flags":["ho_drifa_silver"],"xp":15}),
 T("dr3","Ask what she will do on her first free day","\"Sleep,\" she says. \"Then I am going to wake up, and see that it is late. And then I will turn around and go back to sleep, on purpose.\" She closes her eyes, as if she was already there. \"And after that I will go to a feast and sit down on a bench. And somebody else will have to bring ME the beer.\"",fx={"people":b("drifa",8)}),
 T("dr4","Ask how she met Toste","\"He came in here with a broken string and asked if he could borrow a hair from my horse,\" says Drifa. \"I said that I did not own a horse. I do not even own my shoes. Then he sat down on the floor beside me and said: 'What do you own, then?' And I said: 'The beat.'\"\n\nShe gives the drum a knock. \"Since then he has never started a song without looking at me first.\"",n={"flags":["ta_first_bench_done"]},fx={"people":b("drifa",5)+b("toste",2)})]}
TK["ylva"]={"p":ylva,"where":[W_("harbour","day",flags=["ho_ylva1_done"]),W_("home","evening",bond={"ylva":25},not_flags=["ho_married"]),W_("home","evening",married="ylva")],"greet":[
 G("Ylva has a row of nails between her lips and cannot talk. She waves the hammer at you instead. You take a step back."),
 G("Ylva sees you from far away and hits her thumb. \"That was your fault,\" she calls happily.",flags=["ho_ylva_love"]),
 G("Ylva has come up from the harbour to sit by your fire. She smells of tar and salt, and she has brought fish. \"I was just passing,\" she says. Nobody just passes your farm. It lies at the end of the road.",at="home"),
 G("Your wife sits with her feet on the table, drawing ships on the tabletop with a piece of coal. \"Your aunt has not seen it yet,\" she whispers.",married="ylva")],
 "more":"Ylva takes a deep breath and looks out towards the sea, the way other people look at a friend.","topics":[
 T("yl1","Ask how the ship in the cave is doing","\"She misses me,\" says Ylva. \"I was down there last night and tightened the ropes. I have carved something under the front bench, where nobody can see it.\" She becomes a little shy. \"It is a goat. So that you are on board, in a way.\"",n={"flags":["ho_ylva2_done"]},fx={"people":b("ylva",6)}),
 T("yl2","Ask about her brother","\"Eirik laughed with his mouth full,\" says Ylva. \"He could not swim. He said that a good shipbuilder does not need to.\" She hammers in a nail, very exactly. \"I am angry with him. Is that terrible? I love him, and I am so angry with him that I could scream.\"\n\n\"It is not terrible,\" you say. She nods many times without looking up.",n={"facts":["torgrim_son"],"bond":{"ylva":20}},fx={"people":b("ylva",9),"xp":5}),
 T("yl3","Tell her that she is beautiful","\"I have tar in my ears,\" says Ylva. \"I know,\" you say. She looks at you with narrow eyes to see if you are making fun of her. Then she forgets what she was going to do, picks up the saw, puts it down, and picks up the bread. \"Go away,\" she says. \"No. Stay.\"",n={"flags":["ho_ylva2_done"],"not_flags":["ho_ylva_friend"]},fx={"people":b("ylva",7)}),
 T("yl4","Ask what kind of wedding she wants","\"A short one,\" says Ylva. \"With good food. And I am not going to wear shoes that hurt.\" She is quiet for a moment. \"And I want one empty chair by the wall, with a cup on it. For Eirik. Do you think that people will find it strange?\" \"I will pour the ale in it myself,\" you say. She has to look at the sea for a while.",n={"flags":["ho_with_ylva"],"not_flags":["ho_married"]},fx={"people":b("ylva",12)}),
 T("yl5","Ask if she misses the open sea","\"Every day,\" says your wife. \"And every evening I am glad that I am here. It is very annoying.\" She takes your hand and puts it on the bay that she has scratched into the table top. \"In the summer,\" she says. \"Four weeks. You, me and the ship. And then home again, before your aunt has had time to rearrange everything.\"",n={"married":"ylva"},fx={"people":b("ylva",8)})]}
TK["rurik"]={"p":rurik,"where":[W_("pasture",None,flags=["ho_rurik1_done"]),W_("home","evening",bond={"rurik":25},not_flags=["ho_married"]),W_("home","evening",married="rurik")],"greet":[
 G("Rurik is sitting on a stone with his bone needle and his wool. When he hears steps, he hides it under his cloak. Then he sees that it is you, and takes it out again."),
 G("Rurik stands up so fast when you come that he drops a sheep.",flags=["ho_rurik_love"]),
 G("Rurik fills the whole doorway. He has brought a cheese, and he is holding it in front of him like a shield. \"Tora is with her grandmother,\" he says. \"It was so quiet up there.\"",at="home"),
 G("Your husband is sitting on the floor with a pile of wool in his lap. He is making something very small. When you come in, he holds it up without a word, and his eyes are shining.",married="rurik")],
 "more":"Rurik nods slowly. He is a man who thinks that a silence is also a kind of conversation.","topics":[
 T("ru1","Ask him what he is making","\"A hat,\" he says. \"For Oddveig. She has cold ears, and she will never say so.\" He turns it over. There are tiny fish all around the edge. \"I leave it on the step. She thinks that it is from the goði's wife.\" \"The goði has no wife,\" you say. \"No,\" says Rurik. \"She has not thought of that yet.\"",n={"not_flags":["ho_oddveig_done"]},fx={"people":b("rurik",8)}),
 T("ru2","Ask him about the time when he was a raider","He looks at his hands for a long time. \"I was good at it,\" he says. \"That is the worst thing about it. People think that it was the fighting I dream about. It is not. It is a door. I kicked it in, and inside there was a table laid for supper. Five bowls. Nobody was there. They had run.\"\n\n\"I ate their soup,\" he says. \"I think about that soup every day.\"",n={"bond":{"rurik":20}},fx={"people":b("rurik",12),"xp":10}),
 T("ru3","Ask him how Tora is","His whole face changes. \"She has taught the lamb to sit,\" he says. \"And she has asked me where the moon goes, why worms have no face, and if you are coming to supper.\" He looks at you, and then very quickly at a sheep. \"I could only answer one of them. I said that I hoped so.\"",n={"not_flags":["ho_married"]},fx={"people":b("rurik",7)+b("tora",3)}),
 T("ru4","Ask him if he is nervous about the wedding","\"No,\" says Rurik. The sheep behind him has got ribbons on its horns. He sees that you see it. \"That was to practise,\" he says. After a while he adds: \"Yes.\"",n={"flags":["ho_with_rurik"],"not_flags":["ho_married"]},fx={"people":b("rurik",10)}),
 T("ru5","Tell him that he is a good man","He opens his mouth to say no. You hold up a finger. He closes it again. You can see how hard he is working. \"Thank you,\" says your husband at last, as if it was a word in a foreign language. \"I like it when you say that.\" \"Then I am going to say it tomorrow as well,\" you say.",again=1,n={"married":"rurik"},fx={"people":b("rurik",5)})]}
TK["oddveig"]={"p":odd,"where":[W_("well","day")],"greet":[
 G("Old Oddveig is sitting on her bench in the sun with a bucket of fish. She looks at you, and then at the fish, as if she was comparing."),
 G("Oddveig moves her stick, so that there is room for you on the bench. From her that is the same as a hug.",bond={"oddveig":15})],
 "more":"Oddveig sucks on her one good tooth. \"Do not stand there and block the sun,\" she says.","topics":[
 T("od1","Ask her how one gets to be seventy-nine","\"Spite,\" says Oddveig. She cuts the head off a herring. \"And leeks.\"",fx={"people":b("oddveig",5)}),
 T("od2","Ask her if she has really met Toste before","The knife stops. \"He sang at my mother's wedding,\" she says. \"I was not born yet, but she told me about it all her life. A man with a crooked nose, who carried in the benches. She said that he danced with every old woman in the hall before he danced with a single young one.\"\n\n\"When he came here this spring, he carried in a bench and asked me to dance. I am seventy-nine,\" says Oddveig. \"I danced.\"",n={"flags":["ta_first_bench_done"]},fx={"people":b("oddveig",8)+b("toste",3),"xp":10}),
 T("od3","Bring her something to eat (1 food)","She looks into the bag. She smells it. \"Too much salt,\" says Oddveig, and eats all of it. When you get up to go, she gets hold of your sleeve. \"Tomorrow, too,\" she says, \"if you happen to have nothing better to do.\"",again=1,n={"food":1},fx={"food":-1,"people":b("oddveig",7)})]}
TK["torgrim"]={"p":torg,"where":[W_("harbour","day",flags=["ho_ylva1_done"])],"greet":[
 G("Torgrim is planing a plank. He nods at you. It is a very small nod, and it uses up all the friendliness he had planned for today."),
 G("\"There you are,\" says Torgrim. He shoves a bench towards you with his foot. \"Sit. You can hold the end of this.\"",flags=["ho_engaged","ho_with_ylva"])],
 "more":"Torgrim blows the dust off the plank and looks along it with one eye.","topics":[
 T("to1","Ask him how he chooses the right tree","He stops planing. \"You ask it,\" he says. \"You put your ear against it when the wind is blowing. A tree that creaks has got a crack inside it. A tree that hums will carry you to Iceland.\" He has never said so many words to you at one time. He seems to notice it himself, and closes his mouth.",fx={"people":b("torgrim",8),"facts":["torgrim_praise"]}),
 T("to2","Tell him that his ships are beautiful","\"Hm,\" says Torgrim. He turns his back on you. The conversation is over, and so is the sunshine.",n={"not_flags":["ho_engaged"]},fx={"people":b("torgrim",-4)}),
 T("to3","Ask how it is to work with Ylva now","\"She is better than me,\" he says. He looks around to make sure that nobody has heard it. \"She has been so for three years. I have hung up his axe, and she uses it.\" He runs his thumb along the plank. \"The first morning I heard it, that sound, his axe. I thought for one moment.\" He does not say the rest. \"It is a good sound,\" he says.",n={"flags":["ho_ship_blessed"]},fx={"people":b("torgrim",10)+b("ylva",3)})]}
TK["leif"]={"p":P("leif","Leif","man",8,"The boy who takes cheese. Lives with you now.","Belong to somebody.","Always thinks that he has to pay.","a8_1"),"where":[W_("home",None,flags=["ho_leif_home"])],"greet":[
 G("Leif is stacking firewood. The pile is so neat that it looks like a wall. When he sees you, he stands up straight. \"I have only had one piece of bread,\" he says at once."),
 G("Leif comes running and throws his arms around your waist. Then he remembers himself, lets go, and pretends that he stumbled.",bond={"leif":15})],
 "more":"Leif sits down on the woodpile and dangles his legs.","topics":[
 T("le1","Tell him that he does not have to pay for bread","He looks at you for a long time to find out where the trick is. \"Not even with work?\" he asks. \"Not even with work,\" you say. \"But who is going to stack the wood?\" \"You can stack it if you think it is fun,\" you say. Leif looks at the woodpile. \"I think it is a LOT of fun,\" he says, with great relief.",fx={"people":b("leif",15)}),
 T("le2","Ask him what he wants to be when he grows up","\"Somebody who has a door,\" says Leif. He thinks about it. \"And then I would open it.\"",fx={"people":b("leif",8)}),
 T("le3","Teach him to whistle","It takes the whole afternoon. First he only blows, and then he spits, and then the goat leaves. And then it comes, a thin, clear little note. Leif gets quite scared by it. Then he runs three times around the house and whistles to everybody he can find, including the soup.",n={"bond":{"leif":10}},fx={"people":b("leif",10),"xp":5})]}
gone=["ta_goodbye","ta_spring"]
apart=["ta_m_friendnow","ta_undecided"] # friends now, or not decided: nothing romantic until the hero has said so
TK["toste"]={"p":{k:v for k,v in toste.items()},"where":[W_("home",None,married="toste"),W_("home","evening",flags=["ta_cap_done"],not_flags=gone+["ta_keep_away"],bond={"toste":15}),W_("well","day",flags=["ta_cap_done"],not_flags=gone+["ho_spouse_toste"]),W_("hall","evening",flags=["ta_cap_done"],not_flags=gone+["ho_spouse_toste"])],"greet":[
 G("Toste is mending somebody else's stool. When he sees you, he hits his thumb, says a word in a language you do not know, and smiles. \"Good day,\" he says. \"That was the stool talking.\""),
 G("Toste is sitting in the corner that has the least light and the best view of the door. He tunes his fiddle. It has been in tune for a while.",at="hall"),
 G("Toste is standing outside the gate with a bundle of firewood under his arm. \"I found this,\" he says. \"It looked as if it belonged by a fire. And then I thought that perhaps I did, too.\"",at="home",not_flags=["ho_spouse_toste"]),
 G("Toste sees you, and forgets what he was saying to the person he is talking to. The other man waits for a while. Then he goes away, shaking his head.",flags=["ta_first_kiss"],not_flags=["ho_married"]+apart),
 G("Toste is walking around with a piece of string, measuring everything in secret: the door, the bed, the space under the window. When he sees you, he quickly measures a hen. \"One hen,\" he says.",flags=["ta_engaged"],not_flags=["ho_married"]),
 G("\"There is the married one!\" says Toste. He gets up and bows deeply, and he means it kindly. \"I have made a song for you two. It has only got one verse, because I ran out of words that rhyme with 'happy'.\"",flags=["ho_married"],not_flags=["ho_spouse_toste"]),
 G("Your husband has flour in his beard and is trying to teach the goat to sit. \"She understands everything,\" he says. \"She just does not agree.\"",married="toste"),
 G("Toste is sitting by the cradle that has bread in it, and moves the loaf a little, so that it will lie comfortably. When he sees you, he laughs at himself. \"I am practising,\" he says.",married="toste",flags=["ho_toste_yes"],not_flags=["ho_family"]),
 G("Toste is walking up and down the floor with {child.name} on his arm, singing a terrible song about a troll with no head. He sings it very, very softly. The child is delighted.",married="toste",flags=["ho_family"]),
 G("The snow is lying up to the hatch. Toste has put his fur cloak over your aunt's shoulders and says that he is much too warm. His lips are blue.",season="winter",married="toste")],
 "more":"Toste turns the little hammer he wears around his neck, as he does when he is comfortable. \"Ask,\" he says. \"I shall answer as badly as I can.\"","topics":[
 T("ts1","Ask him where he comes from","\"From the east, over the water,\" says Toste. \"There was a farm, a lake, and a brother who could row faster than me.\" He looks into the fire, or perhaps through it. \"I have been on my way home for a while. But I stop all the time. Somebody always needs a bench carried.\"",fx={"people":b("toste",5)}),
 T("ts2","Ask him what he was like as a boy","\"Terrible,\" he says, and his eyes begin to shine. \"I loved everything that was dead or dangerous. I dug up an old horse skull and slept with it beside my bed. My brother and I scratched pictures of rotting draugar on birch bark, and sent them to each other across the lake. The one who made the other one lose his supper had won.\"\n\nHe leans closer, as if it was a great secret. \"I still do it. I have never quite understood why one is supposed to stop.\"",fx={"people":b("toste",9),"xp":5}),
 T("ts3","Ask him to tell you a really horrible story","You should not have done that. He puts his cloak over his head, and his voice becomes another one. He tells you about a man who heard somebody chewing under the floor. Every night it came from a new place. And every night the sound came a little closer to the bed.\n\n\"What was it?\" you ask, when he does not go on. Toste takes a bite of an apple. He chews. Slowly. He looks at you. You scream so loudly that somebody comes running. He is laughing so hard that he has to hold on to the wall.",n={"heard":["ts2"]},fx={"people":b("toste",10),"xp":5}),
 T("ts4","Ask him why he never says how old he is","\"Because everybody then asks what the secret is,\" says Toste. \"And I would have to say 'porridge', and then there would be no porridge left in the whole country.\" He smiles, but his eyes are watching you. After a while he says: \"Ask me something else. Ask me something that I can answer.\"",fx={"people":b("toste",3)}),
 T("ts5","Ask why he does not play for the great jarls","\"I have been asked,\" he says. \"There was one who offered me a ship full of silver, if I would play only what he liked. He liked three songs. They were all about him.\" He scratches a mark out of the fiddle with his thumbnail. \"I play what I love. If somebody wants to give me soup for it, I am a rich man. If they do not, I have still had a good evening.\"",fx={"people":b("toste",6)}),
 T("ts6","Ask about the old song he was humming","He stops, caught. \"It is from a band of players I was in when I was young,\" he says. \"We were awful. We painted ourselves like corpses, and played so fast and so loud that the cows stopped giving milk. I put that song away a long time ago. I promised myself that I was finished with it.\"\n\nHe drums on his knee. He tries to stop. He cannot. \"But it has started to come back at night,\" he says. \"It knocks. And Drifa has got such a good beat.\"",n={"heard":["ts2"],"bond":{"toste":15}},fx={"people":b("toste",10),"flags":["ho_old_band"],"xp":10}),
 T("ts7","Ask what the small marks on his fiddle mean","\"What do you think?\" says Toste. There are seven of them. You can make out a wave, a bird and an empty circle, but not the other four. You guess that they are places he has been. \"That is a good answer,\" he says. You guess that they are people. \"That is a good answer, too.\"\n\n\"But which one is right?\" you ask. He puts the fiddle back in its bag, very pleased. \"If I tell you, you will stop thinking about it,\" he says. \"And you look so nice when you think.\"",n={"bond":{"toste":10}},fx={"people":b("toste",6)}),
 T("ts8","Tell him about the barrel that walked away","Toste listens with his mouth open. \"And there were flowers?\" he says. \"And everything breaks?\" He puts his hand on his heart. \"That is no thief. That is love. I once knocked down a whole barn because somebody smiled at me.\" He thinks. \"Look for the one who has the most scratches,\" he says.",n={"flags":["q_barrel"],"facts":["alva_flowers"],"not_flags":["ho_barrel_done"]},fx={"people":b("toste",4),"xp":5}),
 T("ts9","Tell him about the hidden folk in the mound","He becomes quiet. \"The one in the blue skirt?\" he asks. You had not said anything about a blue skirt. \"She is honest,\" he says. \"Give her what you have promised her, and never count it out loud.\" Then he adds, almost to himself: \"She always looks at me as if I had forgotten something at her place.\"",n={"flags":["ho_mound_done"]},fx={"people":b("toste",5),"xp":10}),
 T("ts10","Ask him why he turns so red when you come","\"It is the wind,\" says Toste. It is completely still. \"It is a very local wind,\" he says. You wait. He looks at his shoes, and then up again, and that seems to cost him more than lifting an oak tree. \"I have stood in front of kings,\" he says. \"None of them had your eyes. So I had no practice.\"",n={"flags":["ta_ash_tree_done"],"not_flags":["ta_first_kiss","ho_married"],"path":"Love"},fx={"people":b("toste",9)}),
 T("ts11","Take his hand while you talk","He loses the thread in the middle of a word. He looks at your hand in his, as if somebody had given it to him to look after. \"What was I talking about?\" he asks. \"A pig,\" you say. \"It cannot have been important,\" says Toste. He does not let go for the rest of the evening. He tries to eat soup with his left hand, and most of it ends up in his beard.",n={"flags":["ta_first_kiss"],"not_flags":["ho_married"]+apart},fx={"people":b("toste",10)}),
 T("ts12","Ask him if he will walk on again one day","He does not answer at once. \"I always have done,\" he says. \"When the songs are finished, and people have begun to say my name without smiling, I pack my bag. It has been easy.\" He looks at the bag in the corner. There is a spider's web over it.\n\n\"I tried to pack it last week,\" he says quietly. \"I only got as far as the socks.\"",n={"flags":["ta_first_kiss"],"not_flags":["ho_married"]+apart},fx={"people":b("toste",12),"xp":5}),
 T("ts13","Ask him what he is looking forward to most","\"The day after the wedding,\" says Toste. \"Everybody talks about the wedding. But I am thinking about the first morning when nothing at all is happening. You will be cross because I have let the fire go out. Your aunt will be banging the pots. And I will lie there and think: I live here.\"\n\nHe clears his throat. \"I have never said that before,\" he says. \"'I live here.' It feels good in the mouth.\"",n={"flags":["ta_engaged"],"not_flags":["ho_married"]},fx={"people":b("toste",14)}),
 T("ts14","Ask him if he is happy here","\"I burned the porridge today,\" says your husband. \"I have quarrelled with a goat and lost. I have mended the same hole in the roof for the third time.\" He pulls you down on his knee. \"I have not been this happy in,\" he begins, and stops, and counts on his fingers. He runs out of fingers. \"For a long time,\" he says into your neck.",n={"married":"toste"},fx={"people":b("toste",10)}),
 T("ts15","Kiss him in the middle of what he is saying","He was in the middle of a long story about a jarl and an eel. You will never find out how it ended. \"Do that again,\" says Toste after a while. \"I have several boring stories.\"",again=1,n={"married":"toste"},fx={"people":b("toste",5)}),
 T("ts16","Ask him what he wants to teach the child","\"To swim,\" he says at once. \"To be polite to old stones. To carry benches.\" He counts on his fingers. \"To draw something so disgusting that you have to go outside for some air.\" You look at him. \"When it is old enough,\" he adds quickly. \"Four. Five.\"\n\nThen he becomes serious. \"And to come home,\" he says. \"I want to teach it that you can always come home. I am going to need your help with that. I have only just learned it myself.\"",n={"married":"toste","flags":["ho_want_child"],"not_flags":["ho_family"]},fx={"people":b("toste",12)}),
 T("ts17","Ask him how it feels to be a father","He looks down at {child.name}, who has got hold of one of his braids and is trying to eat it. \"I had thought that it would make me feel old,\" he says. \"But it is the other way round. Yesterday I lay on the floor for a whole hour and was a bear.\" He frees the braid with great care. \"I had forgotten how good I am at being a bear.\"",n={"married":"toste","flags":["ho_family"]},fx={"people":b("toste",12)}),
 T("ts18","Ask him if it hurts that you married somebody else","\"Hurt?\" says Toste. He thinks about it honestly, because you asked him honestly. \"It gave a little pull,\" he says. \"The way it does in an old scar before it rains. But I was at your wedding, and I saw your face. One does not become unhappy from seeing such a face.\" He plucks a string. \"Besides, I got a very good song out of it.\"",n={"flags":["ho_married","ta_first_bench_done"],"not_flags":["ho_spouse_toste"]},fx={"people":b("toste",8)}),
 T("ts19","Ask his advice about a gift for {partner.name}","\"Give something that you have made yourself, and made badly,\" says Toste. \"Anybody can buy a ring. But if you carve a spoon that looks like a foot, then {partner.he} will keep it for the rest of {partner.his} life, and show it to everybody who comes to visit.\" He takes a spoon out of his own bag. It looks like a foot. He does not say who made it.",n={"flags":["ho_engaged"],"not_flags":["ta_engaged","ho_spouse_toste"]},fx={"people":b("toste",6)}),
 T("ts20","Ask him what happened to his nose","\"I was young, and we were robbed,\" says Toste. \"There were four of them and four of us. My friends ran, which was clever. I stayed and went on fighting, which was not. So then there were four of them and one of me.\" He was knocked to the ground, and somebody kicked him in the face. Then his friends came back for him, and it was soon over.\n\nHe is smiling while he tells it. \"Was it not terrible?\" you ask. \"Oh, yes,\" he says. \"It was horrible, and so stupid. Nobody needed it.\" He strokes the crooked bone with one finger. \"But I saw one of them afterwards, out of the corner of my eye. The poor man looked much worse than I did.\"",fx={"people":b("toste",8),"xp":5}),
 T("ts21","Ask him if he has a cold","\"No,\" says Toste, and it sounds exactly as if he has a cold. \"I sound like this all the time. It is the nose. The air goes in, gets lost, and comes out in the wrong place.\" He sniffs. \"I have tried everything. An old woman once made me breathe over a pot of onions for three days. After that I sounded the same, but I smelled of soup.\"\n\n\"And when you sing?\" you ask. \"Then people think that I do it on purpose,\" he says, very pleased. \"They say that nobody else sounds like me.\"",n={"heard":["ts20"]},fx={"people":b("toste",7)}),
 T("ts22","Tell him that he snores","\"I do not,\" says your husband. You look at him. \"I hum,\" he says. You tell him that the goat got up in the night and moved to the other side of the wall. He is quiet for a while. \"That goat has never understood music,\" he says.\n\nBut the next evening he has put a small ball of wool on your pillow, one for each ear, with a flower tied around them.",n={"married":"toste"},fx={"people":b("toste",9)})]}
# ---- the barrel
A.append(S("ho_barrel","The Barrel That Walked Away","Tell Ubbe that you know what happened to the barrel","talk","well",{
"tell":st("""You find Ubbe behind the smithy. He is sitting on half a barrel, with the other half in his lap, and trying to put them together with a piece of string.

"The flowers on Alva's step," you say. "The door handle. The barrel that rolled past Njal in the middle of the night."

Ubbe does not run. He only becomes very small, and that is hard for somebody of his size. "The barrel was leaking," he says. "I saw it when I came with the flowers. I thought that if I mended it, then she would be happy, and Yusuf would be happy, and nobody would know that it was me. I only wanted to do something right." He looks at the string. "It rolled away from me. And then it hit the anvil. The ale ran out over the whole floor. Father thinks that it was the goat."

He wipes his nose. "The feast is in three days. Yusuf is going to be ruined. And Alva is going to find out that I am the one who breaks things." There are steps outside. Yusuf is coming around the corner with a lantern in his hand.""",
 c("Take Ubbe by the arm, and help him to tell the truth","talk",o("""You feel how he is shaking. "It was me," says Ubbe. It comes out as a squeak. He tries again. "It was me. It was leaking, and I wanted to help." Yusuf looks at the barrel for a long time. He looks at the string.

"You wanted to mend it," says Yusuf slowly, "with this?" "Yes," says Ubbe. "In the middle of the night? For free?" "Yes." Yusuf takes a deep breath. "Nine winters I have lived here," he says, "and nobody has ever tried to mend anything of mine." Then a voice says from behind him: "Was it YOU who came with the flowers?" It is Alva. Ubbe falls off the barrel.""",None,flags=["ho_ubbe_told"],people=b("ubbe",20)+b("yusuf",12)+b("alva",12),renown=1,xp=35)),
 c("Say that you did it, so that Ubbe is safe","talk",o(""""It was me," you say. "I leaned on it." Yusuf looks at you, and then at Ubbe, who has ale in his hair and string around both his thumbs. He is not a stupid man.

"I see," he says. "You leaned on it, and it rolled all the way across the village." "I am heavier than I look," you say. The corner of his mouth moves. "Three silver," says Yusuf, "and then I have not seen anything." When he has gone, Ubbe hugs you so hard that your feet leave the ground. "I am going to tell her myself," he whispers. "Tomorrow. I promise." The next day the whole village can see that he did.""",None,flags=["ho_ubbe_told"],silver=-3,people=b("ubbe",25)+b("yusuf",6)+b("alva",8),xp=25)),
 c("Get everybody to brew a new barrel before the feast","exp",o(""""Three days," you say. "Can one brew ale in three days?" "No," says Yusuf. "Yes," says your aunt, who has come to find out what all the noise is about. "Weak ale. But it will be wet." And then everything happens at once.

Torgrim makes a new barrel without saying a single word. Grelod comes with malt, and Njal with firewood. Ubbe stirs for two days and one night, because he is the only one who is strong enough, and Alva sits on the edge and tells him when he must stop. When the feast comes, it is the worst ale that anybody has ever tasted. They drink every drop of it.""",None,flags=["ho_ubbe_told"],renown=2,people=b("ubbe",15)+b("yusuf",15)+b("alva",12)+b("torgrim",6),xp=40),
 o(""""We can brew a new one," you say, and you start at once. There is just one thing that nobody thinks of. In the middle of the night the ale begins to rise. It rises, and it goes on rising.

When you open the door to the brewhouse the next morning, a wall of foam comes out, and in the middle of it sits Ubbe, asleep. Alva laughs so much that she has to lie down on the grass. Then she wades in and wipes the foam off his face. "So it was you," she says. And Yusuf stands there with his empty cup, looks at the two of them, and gives up being angry.""",None,flags=["ho_ubbe_told"],people=b("ubbe",15)+b("alva",15)+b("yusuf",6),xp=25),("WIS",12))),
},[ubbe,yusuf,alva],pic="p3_3",who="ubbe",flags=["q_barrel"],facts=["alva_flowers","barrel_night"]))
# ---- nights by the fire (play when you take a long rest)
def N(id,title,steps,cast,**x):
    A.append(S(id,title,None,"talk","camp_night",steps,cast,pic="p1_1",**x))
    for q in A[-1]["steps"].values(): q.update(fx="fire",day=False)
N("ho_n_band","The Loud Old Song",{"a":st("""You wake up because somebody is hitting something in the yard. It is the middle of the night. You go to the door and look out.

Toste is standing in the moonlight. He has painted his face white, with black around the eyes, so that he looks like somebody who has been dead for a month. Beside him sits Drifa with her drum. She has painted herself too, and she is grinning like a wolf.

"We did not mean to wake you," says Toste. "It was the song. It would not stop knocking." He looks like a boy who has been caught in the apple tree. "I swore that I was finished with it. I was sensible for years. And then I thought: Who am I being sensible for?"

"Play it, then," you say.

"It is very loud," says Toste.

"It is about a worm that eats a king," says Drifa happily. "From the inside.\"""",
 c("Paint your own face, and join in","do",o("""Drifa smears cold ash and fat all over your face. Then she starts to beat the drum, faster than you thought that anybody could. Toste does not sing. He growls. It is a sound like a landslide, and it comes out of that kind, quiet man, and he looks happier than you have ever seen him.

You scream along with the parts you understand. All the dogs in the village join in. When it is over, it is dead silent. Then your aunt's voice comes from the house. "AGAIN," says Bergny. "But with more worm." """,None,people=b("toste",20)+b("drifa",12)+b("bergny",5),xp=20)),
 c("Sit down on the step and listen","talk",o("""They play. It is the ugliest and most wonderful thing you have ever heard. Toste growls, the drum thunders, and the hair stands up on your arms. In the middle of the worst part he looks over at you, to see if you are frightened. You are laughing. Then he starts to laugh too, and he loses the beat completely.

Afterwards he sits down beside you, sweaty and with black paint running down his cheeks. "Everybody always tells you to grow up," he says. "I tried it once. It was a very long day." """,None,people=b("toste",18)+b("drifa",10),xp=15)))},[toste,drifa],flags=["ho_old_band"],bond={"toste":15})
N("ho_n_toste_kiss","Two Cups by the Fire",{"a":st("""You cannot sleep. When you get up to put more wood on the fire, there is a knock on the hatch, very soft. Outside stands Toste with two cups in his hands. There is steam coming from them.

"I saw that there was a light," he whispers. "And I had made one cup too many. By accident." He holds out one of them. "I make one cup too many every evening now. It is getting expensive."

You let him in. You sit down on the floor with your backs against the warm stones, shoulder to shoulder. For a long time neither of you says anything. The fire crackles. You can feel that he is breathing a little too carefully.

"When I was younger, I used to think that quiet was something one had to fill," he says at last. "With songs, or jokes, or noise. And then I sit here with you, and I do not want to fill it with anything.\"""",
 c("Lean your head against his shoulder","do",o("""He sits quite still, as you do when a bird has landed on you. After a while his cheek comes down against your hair. "I have forgotten to drink," he says a long time later. "It has gone cold." "So has mine," you say. Neither of you gets up.

When you wake up, it is morning. You are lying in your own bed with his cloak over you. The two cups are standing beside each other on the table. In one of them there is a small, blue flower.""",None,people=b("toste",18),xp=15)),
 c("Kiss him","talk",o("""You put your cup down, turn his face towards you and kiss him. He makes a surprised little sound against your mouth. Then he puts his arms around you and pulls you close, and he kisses you back as if he had been thinking about it for quite some time.

The cups get cold. The fire burns down. "I ought to go," he whispers at last, "before your aunt," and then a voice comes from the other room. "Your aunt has been awake the whole time," it says. "Go home, singer. Come back for breakfast." """,None,romance="toste",people=b("toste",22),xp=15)))},[toste,berg],flags=["ta_first_kiss"],not_flags=["ho_married"]+gone+apart,adult=True)
N("ho_n_ylva","She Cannot Sleep on Land",{"a":st("""You wake up in the middle of the night, and hear somebody walking back and forth in the yard. It is Ylva. She has a blanket around her shoulders and bare feet.

"I was on my way home from the cave," she says. "And then my feet went here instead." She sits down on the step and moves over to make room for you. "I dreamed about him again. Eirik. But this time he was not calling. He was only sitting in the ship, waving."

She pulls the blanket up to her chin. "I do not know if that is better or worse. When he called, I could at least answer.\"""",
 c("Ask what she would have said to him","talk",o("""She thinks for a long time. "That I have finished it," she says. "The ship we drew together, when I was twelve. He wanted a dragon's head on it. I put on a duck instead. I would have told him that it is a duck." And then she laughs, with tears running down her face, and leans against you.

"Hello, Eirik!" she calls out into the dark, loudly, before you can stop her. "It is a duck!" Far away, a dog barks. "There," says Ylva. "He heard that." """,None,people=b("ylva",16),xp=15)),
 c("Put your arm around her and wait for the sun with her","do",o("""You do not say anything. You sit there while the sky slowly turns from black to grey, and from grey to pink. She falls asleep against your shoulder, and she snores, not very loudly, like a small saw.

When the first sunbeam hits her face, she opens one eye. "I do not snore," she says. "No," you say. "That was the goat." """,None,people=b("ylva",14),xp=10)))},[ylva],flags=["ho_ylva2_done"],not_flags=["ho_married"],bond={"ylva":30})
N("ho_n_rurik","Somebody on the Doorstep",{"a":st("""The goat wakes you. She is standing at the door, looking at it. When you open it, Rurik is sitting on the step with his back to you. There is frost on his cloak. He has been there for a long time.

"I was not going to knock," he says. "I had the dream about the door again. And then I wanted to see a door that I have not kicked in." He gets up quickly. "Now I have seen it. It is a very good door. I am going."

He has walked all the way down from the hill in the dark, and he does not even have his shoes on the right feet.""",
 c("Open the door wide, and ask him in for soup","talk",o("""He looks at the open door, and at the table inside, where there are bowls. He does not move. For a moment he seems to be looking at a different house. Then you take him by the hand and lead him in, and put him on a chair.

You give him soup. He holds the bowl in both hands for a long time. "Is it all right?" he asks. "It is yours," you say. "I made it for you." And Rurik Ashmane, who took the gate at Dorestad, eats soup and cries into it, and has three helpings.""",None,people=b("rurik",20),xp=20)),
 c("Fetch a blanket, and sit down on the step beside him","do",o("""You sit down close to him and put the blanket around both of you. He is as cold as a stone. The goat lies down across your feet. "Tell me something ordinary," says Rurik. So you tell him about the price of onions, and about Grelod's war with the goat, and about a sock you have lost.

You talk until you have no voice left. When you look at him, he has fallen asleep sitting up, with his mouth open, and his face is quite calm.""",None,people=b("rurik",18),xp=15)))},[rurik],flags=["ho_rurik2_done"],not_flags=["ho_married"],bond={"rurik":30})
N("ho_n_leif","The Boy Who Counts Doors",{"a":st("""You wake up because somebody is walking around in the dark. It is Leif. He goes to the door and feels it. He goes to the hatch and feels that. Then he walks over to your bed, and stands there quite still and listens.

"What are you doing?" you whisper.

He gives a jump. "I am only checking," he says. "That you are breathing. I check your aunt too. She breathes the loudest." He stands there in a nightshirt that is much too big. "On the ship I was asleep," he says. "When I woke up, he was gone. So it is better if I am awake.\"""",
 c("Lift the blanket, and let him sleep at your feet, next to the goat","do",o("""He is under the blanket before you have finished the sentence. His feet are like two pieces of ice. "I am only going to rest my eyes," he says. "I will hear it if somebody leaves." "Nobody is going to leave," you say. "People say that," says Leif.

He is asleep before he has said the last word. In the morning he is still lying there, right across the whole bed, with one arm around the goat. You have slept on the floor. It was worth it.""",None,people=b("leif",20),xp=15)),
 c("Say that you can take turns to keep watch","talk",o(""""I will take the first watch," you say. "Then I will wake you." He thinks about it. It is a proper plan, and he likes proper plans. "Do you promise to wake me?" "If anything happens," you say.

You sit on the edge of his bed until he sleeps. Nothing happens. The next night he asks if you can take the first watch again. After a week he forgets to ask.""",None,people=b("leif",18),xp=15)))},[P("leif","Leif","man",8,"The boy who lives with you now.","Belong to somebody.","Always thinks that he has to pay.","a8_1"),berg],flags=["ho_leif_home"])
A.append(S("ho_feast","A Feast by the Fire","Invite everybody you know to a feast (4 silver)","adv","home",{
"f1":st("""You roll out a barrel, and your aunt puts the big pot over the fire. The rumour spreads faster than the smell. Soon the yard is full of people. Somebody has brought a bench. Somebody has brought a sheep. Nobody knows who invited Grelod's cousin.

Sparks fly up towards the stars. Drifa starts to beat the drum, slowly at first, and then not slowly at all. Everybody looks at you. It is your feast. What are you going to do?""",
 c("Dance until your shoes fall apart","do",o("""You dance with your aunt. You dance with Hroar, who counts out loud and swears when he gets it wrong. You are lifted up, thrown around and caught again. Then both your shoes give up at the same time, and you go on barefoot.

Late in the night you lie on your back in the grass with a whole ring of people around you, all of them breathing like cows. "Again tomorrow?" gasps somebody. "NO!" everybody shouts at once.""",None,xp=15),
 o("""You dance so well that everybody makes room for you. That is the problem. Nobody is standing between you and the pot. When they have fished you out, there is a piece of cabbage on your head, and the applause will not stop.

"That was a new one," says your aunt. "What do you call that dance?" "Soup," you say.""",None,hp=-1,xp=10),("DEX",12)),
 c("Tell the story of the goat on the roof","talk",o("""You stand up on the bench and tell the story, and this time there is even more goat in it. Your aunt corrects you the whole time. In the end she gets up on the bench too, and plays herself. The goat walks through the audience at exactly the right moment, and gets the biggest applause of the evening.

You look out over all the faces in the firelight. In the spring you hardly knew their names.""",None,xp=15)),
 c("Sit down at the edge, and watch the people you have become fond of","exp",o("""You sit down in the shadow with a warm cup. You see who is dancing with whom. You see who is filling whose cup, and who thinks that nobody is looking. Old Oddveig is sitting there, beating time with her stick. Njal is showing somebody how big it was, and he needs two men to hold up the other end.

Your aunt comes and sits down beside you without a word. She has got soup on her nose. You sit there together until the fire goes out.""",None,people=b("bergny",6),xp=15)))
},[berg,drifa],pic="p1_2",flags=["ho_start_done"],time=["evening"],repeat=True,silver=4,feast=True))
A[-1]["steps"]["f1"].update(fx="fire",day=False)
for q in A:
    if q["id"] in("ho_n_band","ho_n_ylva","ho_n_rurik"):
        for t in q["steps"].values(): t["pic"]="p1_2"; t.pop("fx",None)
FACTS_NEW={"alva_flowers":"Somebody leaves flowers for Alva every night, and breaks something every time.","barrel_night":"Njal saw a boy running after a barrel in the night. It rolled towards the smithy.","ubbe_nights":"Ubbe comes home at sunrise with flowers in his hair and scratches on his arms."}
QUESTS=[{"title":"Fill the empty chairs","start":"ho_start_done","end":"ho_family","steps":[["ho_start_done","Get to know the people in Alder Bay. Take the time you need."],["ho_engaged","You are engaged. Get married in the hall, in the daytime."],["ho_married","You are married. Live your life together, and get ready for the winter."],["ho_want_child","You both want a child. Go home."],["ho_family","The chairs are full."]]},
{"title":"The Barrel That Walked Away","start":"q_barrel","end":"ho_barrel_done","log":"You found out where the barrel had walked.","hold":{"days":7,"why":"Yusuf cannot wait longer than a week for his barrel","drop":"Let the barrel go","lost":"Yusuf never found out what happened to his best barrel."},"steps":[["q_barrel","Yusuf's best ale is gone. Ask Alva in the hall and old Njal by the harbour. When you know enough, talk to Ubbe in the village."],["ho_barrel_done","Ubbe wanted to mend the barrel. Yusuf has forgiven him, and Alva has found out who came with the flowers."]]},
{"title":"A Blessing from Torgrim","start":"ho_ylva_love","end":"ho_with_ylva","steps":[["ho_ylva_love","You love Ylva. Find out what her father cares about, and then talk to him by the harbour."],["ho_with_ylva","Torgrim has said yes."]]},
{"title":"A Blessing from Oddveig","start":"ho_rurik_love","end":"ho_with_rurik","steps":[["ho_rurik_love","You love Rurik. Find out what Oddveig wants to hear, and then talk to her in the village."],["ho_with_rurik","Oddveig has said yes."]]},
{"title":"The Man with the Fiddle","start":"ta_first_bench_done","end":"ta_end","log":"Your story with Toste found its shape.","steps":[["ta_first_bench_done","A singer has come to Alder Bay. Look for him where people gather, and in the places where you walk alone."],["ta_end","You know how your story with Toste turned out."]]}]

# ================================================================ love by the fire: they ask, you say yes or no. Nothing is shown, it is only mentioned.
def A_(lvl,ask,yes,no,**n): return {"lvl":lvl,"ask":ask.strip(),"yes":yes.strip(),"no":no.strip(),"needs":n}
NIGHTS={}
NIGHTS["alva"]={"bond":18,"needs":{"flags":["ho_flirt_alva"],"not_flags":["ho_ubbe_told"]},"asks":[
A_("casual","""You are about to put out the lamp when somebody throws a small stone at the wall. Then another one. The third hits you on the forehead.

"Sorry!" whispers Alva from the yard. "I was aiming at the hatch." She has let her hair down, and she has brought half a honey cake wrapped in a cloth. "I have carried ale for forty people today," she says, "and every one of them wanted something from me. So I started to wonder what I wanted."

She breaks the cake in two and gives you the bigger piece. "I am not looking for a husband or a wife," she says. "I want somebody who is nice, and who makes me laugh. Only for tonight. The hayloft is dry. Do you want to?\"""",
"""\"Yes," you say with your mouth full of cake. "Good," says Alva. "I had a whole speech ready in case you had to think about it. I am glad that I do not have to use it. It had a poem in it."

In the morning she has hay in her hair, and she steals your breakfast.""",
"""\"Not tonight," you say. Alva sighs and looks at the cake. "Well, then I would like that piece back," she says. You look at each other, and then you both begin to laugh.

She sits down beside you anyway, and you eat the whole cake together. "I will ask again some time," she says as she leaves. "I like the cake." """),
A_("casual","""Alva is sitting on your fence with her shoes in her hand. "Do you know what the best thing about you is?" she asks. "You never ask me to fetch anything."

She jumps down. She is standing quite close now, and she smells of smoke and apples. "The hall is closed, Yusuf is asleep, and I am wide awake," she says. "I could go home and count the holes in my blanket. Or you could come up to the hayloft with me." She lifts one eyebrow. "The blanket has eleven holes, by the way. I have done it before.\"""",
"""You take her by the hand. "Race you," says Alva, and she wins, because she has stolen your shoe.

When the sun comes up, she is sitting in the opening of the loft with a straw between her teeth. "Twelve," she says. "I have found a hole in yours." """,
"""\"I am so tired that I could sleep standing," you say. "Oh, you poor thing," says Alva, and she means it. She turns you around and gives you a small push towards the door. "Sleep. The holes in my blanket are not going to run away." """),
A_("love","""Alva comes without any cake this time, and without any jokes. She sits down beside you and looks into the fire for a while.

"I have a problem," she says. "It was supposed to be only for fun. And then today I heard a funny story, and before I had even finished laughing, I was thinking that I had to tell it to you." She pulls at a thread in her sleeve. "I do not know what it is called when it gets like that. I still do not want to get married. But I do want to be here tonight, with you. Not because I am bored. Because it is you. Is that all right?\"""",
"""\"It is all right," you say, and you kiss her. She holds you for a long time first, without a word, and that is very unlike her.

Late in the night she tells you the funny story. She laughs so much that she never gets to the end of it.""",
"""You tell her that you like her very much, but not tonight. She thinks about it. "It does not feel as bad as I thought it would," she says, surprised. "I said it out loud, and the roof did not fall down."

She leans her head on your shoulder, and tells you the funny story instead. """)]}
NIGHTS["yusuf"]={"bond":18,"needs":{"flags":["ho_flirt_yusuf"]},"asks":[
A_("casual","""There is a knock, three times, very politely. Yusuf is standing outside with a small pot in his hands. The lid is on, and it smells of cinnamon.

"I have made pears with honey," he says. "I made them for two people. That was perhaps a little bold of me." He has trimmed his beard. "I am forty-one years old, and I will speak plainly, because it saves so much time. I like your company. I like it a great deal. I am asking if you would like to spend the night with me. If you say no, you still get the pears. I am an innkeeper. The food never depends on the answer.\"""",
"""\"Come in," you say, "before the pears get cold." "They are supposed to be cold," says Yusuf. "But I will not argue tonight."

He has gone to open the hall when you wake up. Beside the bed there is a warm bread, and a cup that has been rubbed until it shines.""",
"""\"I would like the pears," you say, "but only the pears tonight." He puts his hand on his heart and bows. He does look a little disappointed. Then he sits down, and he cuts them up for you.

"In my father's house we used to say that a good evening has many doors," he says. "This was a very good one." He asks for the recipe for your aunt's soup before he goes. """),
A_("casual","""Yusuf has taken off his apron. You hardly recognise him without it. "I have washed two hundred cups," he says, "and I kept washing the same one, because I was thinking about you. It is now the cleanest cup in the North."

He smiles, and then he becomes a little shy. "I have a room with a real bed behind the hall. It came all the way from Miklagard, in eleven pieces. I would be very happy if you came home with me tonight. Only if you want to.\"""",
"""\"Eleven pieces?" you say. "I must see that." He laughs with his whole stomach and offers you his arm.

The bed turns out to have ten pieces. The eleventh has been missing for nine years, and it falls down in the middle of the night. You are both lying on the floor, laughing, when the cook starts to bang on the wall. """,
"""You thank him, and say that you want to sleep in your own bed tonight. "Then sleep well," says Yusuf warmly. "I will go home and see if I can find another cup." He turns around at the gate and waves. """),
A_("love","""Yusuf sits down by your fire and says nothing. That has never happened before. At last he takes a small brass key from around his neck.

"This is for my chest," he says. "My mother's letters are in it, and a little saffron, and a map of the way home. I have looked at that map every winter for nine years. This winter I forgot to." He turns the key around in his hand. "I think that it is because of you. I would like to stay with you tonight. And this time I am not only asking because the evening is nice. My heart has moved in here. I thought that you ought to know.\"""",
"""You close his fingers around the key, and you hold his hand. "Stay," you say. He has to clear his throat twice before he can answer.

In the night you wake up and hear him say something very softly in the language he had as a child. "What does it mean?" you ask. "It means that I am home," says Yusuf. """,
"""You tell him that it makes you happy to hear it, but that you want to be alone tonight. He nods slowly. "A heart that has travelled so far can wait for one more night," he says. He puts more wood on your fire before he goes, so that it will last until the morning. """)]}
NIGHTS["ylva"]={"bond":28,"needs":{"flags":["ho_ylva2_done"],"not_flags":["ho_ylva_friend"]},"asks":[
A_("casual","""Ylva is standing in the door with wet hair. She has washed. You can tell that she has done it for a reason, because she has tar left only on one ear.

"I am bad at this," she says. "Talking. So I will say it the way I would say it about a boat." She takes a deep breath. "The weather is good, the tide is right, and I would like to take you out tonight. No promises about how far. It does not have to mean anything big. There is a pile of sails in the boathouse, and they are soft." She has turned completely red. "I am talking about sleeping with you. I noticed that it might not have been clear.\"""",
"""\"It was clear," you say. "I just wanted to hear the end." She hits you on the arm. Then she takes your hand and pulls you with her down the hill so fast that you lose your cloak.

You find it in the morning. A gull is sitting on it.""",
"""\"Not tonight," you say, "but it was a very good boat speech." "Was it?" says Ylva. She looks disappointed for about one breath, and then proud. "I practised on the goat," she says. "She walked away in the middle." """),
A_("love","""You are sitting by the fire when Ylva puts her head in your lap, just like that, as if it had always been its place. She smells of wood and sea.

"When I am out there, I always know where the land is," she says. "I can feel it in my back. Lately it has not been the land that I feel." She turns her face up and looks at you. "It is you. That is terribly inconvenient. You move around all the time."

She reaches up and pushes a lock of hair away from your forehead with a rough finger. "Come and lie with me tonight," she says quietly. "I do not want to sail anywhere.\"""",
"""You bend down and kiss her, upside down, and you bump your noses together. She laughs into your mouth. Then she does not laugh any more, and she pulls you closer.

She sleeps the whole night without dreaming. In the morning she lies looking at her hands. "They did not hammer," she says. "They always hammer when I sleep." """,
"""You stroke her hair and say that you are too tired tonight. "Good," says Ylva and shuts her eyes. "Then I can stay lying here." You are both asleep before the fire has burned down, and in the morning your leg is completely dead. """),
A_("love","""Ylva has carved something for you. She throws it to you across the fire, because she does not dare to hand it over. It is a small wooden peg.

"It is the one that holds everything together," she says. "In a ship. There is just one. If you pull it out, you have a pile of planks." She stares hard at the fire. "I am not saying that you are a peg." It is quiet for a while. "I am saying that you are a peg," says Ylva. "Can I sleep here tonight? With you, I mean. Really with you.\"""",
"""You put the peg in your pocket, and hold out your arms. She walks straight into them, so hard that you both nearly end up in the fire.

"I love you," she says long afterwards, out into the dark, quickly, the way one pulls out a splinter. "There. Now I have said it. Go to sleep." """,
"""You say that you want to keep the peg for ever, and that you need to sleep alone tonight. "You can do both," says Ylva. She kisses you on the forehead. On her way out she whistles, and she is not in tune. """),
A_("spouse","""Your wife is standing on one leg, trying to get her boot off. "Your aunt is staying with Oddveig tonight," she says. "I have paid her. In herring." The boot comes loose, flies across the room and lands in the soup.

You both look at the pot. "We can deal with that in the morning," says Ylva. She sits down on the edge of the bed and pats the place beside her. "Come here, you. I have missed you all day. I hammered your name into a plank, and now I have to explain it to my father.\"""",
"""You blow out the lamp and go to her. "Was it at least spelled right?" you ask. "No," whispers Ylva, and pulls the blanket over you both.

In the morning your aunt comes home and lifts the lid off the pot. The scream can be heard all the way down to the harbour. """,
"""\"I can only just manage to keep my eyes open," you say. "Then shut them," says your wife. She lies down behind you and puts her cold feet against your legs. "But the herring was wasted," she mumbles into your neck. """)]}
NIGHTS["rurik"]={"bond":28,"needs":{"flags":["ho_rurik2_done"],"not_flags":["ho_rurik_friend"]},"asks":[
A_("casual","""Rurik has been standing outside your door for a while. You know it, because the goat has been standing on the inside, staring at it.

"I have a question," he says when you open. "You are allowed to say no. I would like you to know that first. If you say no, I will go home, and tomorrow I will say good morning, as usual." He has his hat in his hands, and he is wringing it like a wet cloth. "Tora is with her grandmother. The hut is warm. I have washed the blanket." He looks at the ground. "I would like not to be alone tonight. And I would like it to be you. It does not have to be more than that.\"""",
"""You take the hat out of his hands before he pulls it apart. "I would like that too," you say. He breathes out so hard that the lamp nearly goes out.

You wake up in the hut on the hill with three lambs in the bed. "They usually do not come in," says Rurik. He is a very bad liar. """,
"""\"Not tonight, Rurik," you say, and you put a hand on his arm. He nods. His shoulders sink a little, and then he straightens them. "Good night, then," he says.

The next day he stands by the fence, just as he promised. "Good morning," says Rurik, and he smiles. """),
A_("love","""Rurik is sitting beside you by the fire. He has moved a little closer each time he put on more wood, and now there is no space left between you.

"I had a dream last night," he says. "I was standing outside a door. I always am. But this time I knocked." He looks at you, and there is something in his eyes that you have not seen there before. It takes you a while to understand that it is peace. "You opened," says Rurik.

He takes your hand and holds it against his cheek. "I love you," he says. "I would like to stay tonight, if you want me to.\"""",
"""\"I want you to," you say. He kisses you slowly, as if he had all the time in the world, and when you put your arms around him, you can feel that he is not on his guard any more.

He sleeps like a stone. In the morning he is embarrassed. "I snored," he says. "You sang," you say. "It was a lullaby. For a sheep." """,
"""You lean your forehead against his, and say that you are not ready tonight. "That is good," says Rurik. "Then I know that you say so, when you are not." He puts his arm around you, and you sit there until the fire has turned to embers, and it is one of the best evenings you have had. """),
A_("spouse","""Your husband has laid the table. There are two bowls, two cups and a small bunch of clover in an old boot. "I could not find anything else to put it in," says Rurik.

He waits until you have eaten. He waits until you have finished telling him about your day. Then he clears his throat. "Tora has gone with your aunt to Oddveig's to learn a rude song," he says. "They will not be back before the morning. I thought that perhaps," and there he stops, and he looks at the bed, and then at the ceiling, as if it was the ceiling's fault. You have been married for some time. He still turns red all the way down his neck.""",
"""\"You thought that perhaps what?" you ask. "You know very well what," says your husband. You do. You take him by the beard and pull him with you.

In the morning Tora comes home and sings the song. It has nine verses. Rurik puts his head under the pillow. """,
"""\"Can we just lie close together?" you ask. "Yes," says Rurik at once. He lifts up the blanket, and you creep in under his arm, where it is always warm. "This was actually the part I was looking forward to most," he says after a while. """)]}
NIGHTS["toste"]={"bond":30,"needs":{"flags":["ta_first_kiss"],"not_flags":gone+apart,"path":"Love"},"asks":[
A_("love","""The fire has burned low. Toste has been tuning the same string for a very long time. In the end he puts the fiddle away.

"I am going to ask you something," he says, "and I have made three songs so as not to have to. They were all bad. In one of them you were a trout." He takes a breath. "I am good at arriving, and I am good at leaving. I have never learned the part in the middle, where one stays until the morning because one wants to." He looks up at you. His eyes are grey-green in the daytime. In the firelight they are light brown. "I would like to stay until the morning. With you. All of it, if you want it too. And if you do not, I shall sing you the one about the trout.\"""",
"""\"Stay," you say. He sits quite still, as if he had to hear it one more time inside his head. Then he takes your face between his hands and kisses you, and he is shaking a little, and he laughs at himself for it.

He is still there in the morning. He looks at least as surprised as you are. "So this is what it is like," says Toste to the ceiling. """,
"""\"I want to hear about the trout," you say. His whole face cracks into a smile. There is a little disappointment in it, and a great deal of warmth. "You will regret that," he says.

It has fourteen verses. You do regret it. You fall asleep against his shoulder during the ninth, and he sings the rest of them very quietly to the goat. """),
A_("love","""It is late. Toste ought to have gone long ago. He has said good night four times now, and each time he has found something he needed to mend first.

"The stool is finished," he says. "The door is finished. I have even mended the bucket, and there was nothing wrong with the bucket." He puts down his knife and comes over to you. "I do not want to go," he says simply. "I want to put out that lamp, lie down beside you, and forget that there is a road outside. May I?\"""",
"""You put out the lamp yourself. "What about the bucket?" you whisper. "The bucket has to manage on its own," says Toste, close to your ear.

He wakes you at sunrise with a kiss on the shoulder. Your aunt has put out one bowl too many on the table. She says that she counted wrong. """,
"""You take his hand and say that you would rather sleep tonight. "Then I shall go," says Toste, "and this time I mean it." He kisses you on the palm of your hand, and closes your fingers around it. "Keep that one until tomorrow," he says.

A little later you hear him come back. He has forgotten his shoes. """),
A_("spouse","""Your husband is lying on his back on the bed with a cloth over his face. "I am dead," he says from under it. "I have carried benches the whole day. There is only one thing that can bring me back to life."

"Soup?" you ask.

"No."

"Onions?"

One corner of the cloth is lifted. A grey-green eye looks at you. "The old songs say nothing about it, since we do not have any," says Toste. "But I have heard from reliable sources that one must be kissed by one's own spouse. For quite a long time. And then one has to see where it leads.\"""",
"""You sit down on the edge of the bed and kiss the corpse. It turns out to have a surprising amount of life left in it. "It is working," mumbles Toste. "Do not stop, whatever you do."

Much later he lies with his nose in your hair. "I think I may have to die tomorrow, too," he says. """,
"""You pull the cloth back down over his face. "Rest in peace," you say. He laughs so much that the bed shakes.

Then he makes room for you on his arm, and you lie there side by side, and he tells you an utterly disgusting story about a finger, until you fall asleep. """),
A_("spouse","""Toste has put the fiddle on the wall and swept the floor. He has also combed his beard, and that makes you suspicious.

"What have you done?" you ask. "Nothing," says your husband. "Yet." He comes over and puts his arms around you from behind, and rests his chin on your shoulder. You stand like that for a while and look at the fire.

"I have slept in the houses of kings," he says into your neck. "I have slept in ditches, and once inside a whale. And every single evening I now walk in through that door and think: here. This is the one." He kisses you behind the ear. "Come to bed, my love. It is cold there without you.\"""",
"""You turn around in his arms. "Inside a whale?" you ask. "I will tell you tomorrow," says Toste. He never does.

You fall asleep with his hand in yours. He holds on to it the whole night, even when he turns over, and in the morning you are lying in a knot. """,
"""\"I have a headache," you say, "but do go on about the whale." He sits down at once, takes your head in his lap and strokes your forehead with his rough thumbs. "It was dark," he says, "and it smelled of herring." You are asleep before he has got any further, and he does not move for the rest of the night. """)]}
# topics that belong to it
TK["alva"]["topics"]+=[
 T("al7","Flirt with her a little","\"You have foam on your nose,\" you say. \"Have I?\" says Alva. She does not wipe it off. She leans over the table. \"What are you going to do about it?\" You wipe it off with your thumb, slowly. Behind her, three men have stopped drinking to watch.\n\n\"Hm,\" says Alva and smiles. \"I must remember to spill more often.\"",n={"bond":{"alva":10},"not_flags":["ho_ubbe_told","ho_engaged","ho_married","ta_engaged"],"heart":"woman"},fx={"flags":["ho_flirt_alva"],"people":b("alva",8)}),
 T("al8","Ask her if she slept well","\"Like a log,\" says Alva. \"A log with hay in its ears.\" She puts a cup down in front of you without your having asked for it. There is a heart drawn in the foam. It could also be a turnip. \"It is a turnip,\" she says, but her ears are pink.",n={"flags":["ho_night_alva"]},fx={"people":b("alva",5)})]
TK["yusuf"]["topics"]+=[
 T("yu9","Flirt with him a little","\"This is the best soup I have ever tasted,\" you say, and you look at him and not at the bowl. Yusuf stops rubbing the cup. \"Is that so?\" he says. \"And if I tell you that the cook made it?\" \"Then I shall have to come back until you have made one,\" you say.\n\nHe laughs, and then he smooths his beard. For the rest of the evening you get the good spoon.",n={"bond":{"yusuf":10},"not_flags":["ho_engaged","ho_married","ta_engaged"],"heart":"man"},fx={"flags":["ho_flirt_yusuf"],"people":b("yusuf",8)}),
 T("yu10","Ask him if anybody has noticed anything","\"Nobody,\" says Yusuf. \"I have been very careful.\" At the next table four people lift their cups to you. The cook winks. \"I may have been singing in the kitchen,\" says Yusuf.",n={"flags":["ho_night_yusuf"]},fx={"people":b("yusuf",5)})]
TK["ylva"]["topics"]+=[T("yl6","Say that you are thinking about the night you spent together","She misses the nail. She misses it once more. \"I am working,\" says Ylva sternly. Then she looks around to make sure that nobody is watching, takes hold of your shirt and gives you a quick kiss that tastes of salt. \"There,\" she says. \"Now I shall have to do this whole plank again.\"",n={"flags":["ho_night_ylva"]},fx={"people":b("ylva",5)})]
TK["rurik"]["topics"]+=[T("ru6","Ask him if he slept well","\"Yes,\" says Rurik. He thinks. \"I did not know that one could,\" he adds. He turns around to look for something, and you see that he has his shirt on inside out. You decide not to tell him. The sheep already know.",n={"flags":["ho_night_rurik"]},fx={"people":b("rurik",5)})]
TK["toste"]["topics"]+=[T("ts23","Tell him that he hums in his sleep","\"What do I hum?\" asks Toste. You hum it for him. He becomes quite still. \"I have not thought about that one since I was a boy,\" he says. \"My brother and I used to sing it in the boat, to scare the pike.\" He looks at you, and his eyes are shining. \"It must be you,\" he says. \"I only dream about nice places now.\"",n={"flags":["ho_night_toste"]},fx={"people":b("toste",8)})]
# how each of them takes the news of a child
NEWS={"alva":"""Alva sits down on the ground, right where she is. "Me?" she says. "You? Us?" Then she starts to laugh, with her hand over her mouth, and it takes a while before you see that she is also crying a little. "It will be the loudest child in the whole North," she says.""",
"yusuf":"""Yusuf says nothing at all. He takes your hands, and turns them over, and kisses first one and then the other. "I have fed half of the North," he says at last, and his voice does not quite carry. "And now I shall have somebody of my own to cook for.\"""",
"ylva":"""Ylva looks as if somebody had hit her with an oar. "There is going to be a small person," she says slowly, "who has never seen the sea." She has got up already. "I have to build a boat. A very small boat.\"""",
"rurik":"""Rurik sits down heavily. He holds out his big hands and looks at them for a long time. "I have made Tora's shoes," he says. "I still have the pattern." And then he puts those hands over his face, and his shoulders shake, and you understand that he is happy.""",
"toste":"""Toste opens his mouth, and nothing comes out. He, who always has a song or a joke ready, has nothing. He goes down on his knees in front of you and leans his forehead against you. "Of our own blood," he whispers. When he looks up, he is laughing, and the tears are running down into his beard. "I must tell the goat," he says."""}

PL=[["home","Your aunt's farm","p1_1","Warm, small and always smelling of soup."],["well","The village","p1_2","The well, the houses and everybody's business."],["harbour","The harbour and boatyard","p4_3","Tar, gulls and new ships."],["hall","The hall","p2_1","Ale, music and strangers in the evening."],["pasture","The hill with the sheep","p1_4","Wind, wool and a wide view."],["grove","The grove of the gods","p2_2","Quiet trees and old stones."],["mound","The old green mound","p7_2","Nobody lets their animals walk here."],["forest","The forest path","p5_2","Birches, birds and small footprints."],["lake","Reed Lake","p5_3","An hour away. An inn, a ferry and a cart with a red sail."]]

# ---------------------------------------------------------------- the full moon: a promise with a date
TK["njal"]["topics"]+=[T("nj6","Ask him what he does out there at night","Njal looks over his shoulder before he answers. \"I row out to the island when the moon is full,\" he says. \"But never any further than that. There is a flat rock out there, the outermost one. When I was twenty, I rowed past it at the full moon, and there was somebody singing on it. Many of them. And there were seal skins hanging on the stones, as clothes hang outside a house when people have gone swimming.\"\n\nHe is quiet for a while. \"I rowed home,\" says Njal. \"I did not dare to stay. I have thought about it every full moon for forty-eight years. I am too old to row that far alone now.\" He looks at you. \"But if there were two of us?\"\n\nYou agree to meet him here by the harbour, on the evening of the next full moon.",n={"bond":{"njal":8}},fx={"people":b("njal",8),"flags":["q_moon"]})]
A.append(S("ho_moon","The Dance on the Outermost Rock","Row out with Njal, as you promised","adv","harbour",{
"row":st("""The moon comes up over the bay, round and yellow and much too big. Njal is sitting in the boat already. He has combed his beard. You have never seen him do that before.

You row for a long time. The sea is as smooth as oil, and nobody says anything. Then Njal lifts his hand, and you let the oars rest. You can hear it now. Somebody is singing, a slow song without any words, and it sounds as if the sea itself was humming.

You let the boat drift in behind a stone. On the flat rock, in the middle of the moonlight, there are ten or twelve people dancing in a ring. They have wet hair and bare feet. And all along the edge of the rock, right beside you, lie their skins: grey seal skins, still warm, with the night dew on them.

Every child in Alder Bay knows this. The seal folk may take off their skins and dance when the moon is full. The one who loses the skin can never go home again. Njal is holding on to the side of the boat so hard that his knuckles are white. "She is there," he whispers. "The one who sang. She has not changed at all." """,
 c("Leave the skins alone, and ask politely if you may come closer","talk",o("""You stand up in the boat so that they can see you, and hold out your empty hands. The song stops. Twelve pairs of big, dark eyes look at you. "We have not touched anything," you say. "We only wanted to hear."

Nobody moves. Then a woman with grey in her black hair steps out of the ring. She does not look at you. She looks at Njal. "You are the boy who rowed away," she says. "I have wondered about you." She holds out her hand to him, and it is wet, and it does not shake at all.""","dance",people=b("njal",14),xp=25),
  o("""You stand up in the boat. That was not a good idea. The boat goes one way and you go the other, and you hit the water with a splash that they must have heard in the hall.

When you come up again, the song has stopped. A strong hand takes hold of your collar and lifts you up on the rock like a kitten. It is a woman with grey in her black hair, and she is trying hard not to laugh. "Is this one yours?" she asks Njal. Then she looks at him once more. "Oh," she says. "You are the boy who rowed away." ""","dance",hp=-2,people=b("njal",12),xp=15),("CHA",12)),
 c("Tell Njal to go alone, and keep watch over their skins for them","talk",o("""\"You go," you whisper. "I will sit here and see to it that nobody touches the skins." Njal looks at you for a long time. Then he climbs over the side of the boat, with his boots in his hand.

You see him walk out into the moonlight. The song stops. A woman with grey in her black hair turns around, and puts her hand over her mouth. Then she comes to meet him. After a while she looks over at you, sitting there beside twelve seal skins with your hands on your knees. She nods, slowly, as one nods to somebody one will remember. "Come here, too," she says. "Nothing gets stolen from a guard like that." ""","dance",people=b("njal",18),xp=25)),
 c("Take one of the skins, so that they have to listen to you","do",o("""Your hand is already on the closest skin. It is soft, and warm, and it feels as if it was breathing. The song breaks off as if somebody had cut it with a knife.

A young man falls down on his knees in the middle of the ring. It is his. He does not say anything. He only looks at you, and you have never seen anybody so afraid.

"Put it back," says Njal. You have never heard him use that voice before. "I have been ashamed for forty-eight years that I ran away. I have never had to be ashamed of anything worse than that." You put it back. Your face is burning. It takes a long time before anybody sings again. But a woman with grey in her black hair has begun to look at Njal.""","dance",people=b("njal",-6),moral={"honor":-2}))),
"dance":st("""They make room in the ring for Njal. He dances like a man who has not danced since he was twenty, and that is exactly how it is. He steps on toes. He laughs out loud. The woman with the grey in her hair holds his hand the whole time.

You sit on the edge of the rock with your feet in the water, and the song goes right through you. You understand no words, but you know what it is about all the same: about deep water, and about coming up, and about the ones who sit in houses with a light in the window.

When the moon has begun to sink, they take their skins, one after another. The woman stays until the last. "You could come with me," she says to Njal. "It does not hurt." He looks at her. He looks at the dark land behind him, where there is a single light in Alder Bay. Then he turns to you. "What do you think?" asks the old man.""",
 c("Say that you would miss him every single day","talk",o("""Njal swallows. "Who would then sell them bad herring?" he says at last. The woman smiles. She does not seem surprised. "I will come here again," she says. "Every full moon. You know where it is now." Then she pulls the skin over her shoulders, and there is a seal on the rock, and then there is only a ring in the water.

You row home. The old man sits in the stern and hums. At the pier he puts something in your hand. It is a small, smooth stone with a hole in it. "She gave me two," he says.""",people=b("njal",20),gear_add=["A smooth stone with a hole in it"],xp=35)),
 c("Say that only he can know that, and that you will not be angry","talk",o("""He thinks about it for so long that the moon touches the sea. "I have been longing for this for forty-eight years," says Njal slowly. "I believe that I have become rather fond of the longing." He kisses the woman's hand, quite awkwardly. "May I come at the next full moon?" "I have waited for a boy who rowed away," she says. "I can wait for a man who comes back."

He rows the whole way home himself. He will not hear about any help. When you lie in your bed that night, you can hear somebody singing down by the harbour, not very well, and very happily.""",people=b("njal",22),xp=40))),
},[njal],pic="p4_1",who="njal",flags=["q_moon"],moon=1,time=["evening"]))
A[-1]["steps"]["row"].update(day=False);A[-1]["steps"]["dance"].update(day=False)
A[-1]["cast"]=[njal,P("sealwoman","The woman from the sea","woman","ancient","One of the seal folk.","Dance until the moon goes down.","Never forgets anybody.","a2_2",["woman with grey=A woman from the sea","The woman=The woman from the sea"])]
QUESTS+=[{"title":"The Dance on the Outermost Rock","start":"q_moon","end":"ho_moon_done","moon":1,"log":"You rowed out with Njal at the full moon, and saw the seal folk dance.","steps":[["q_moon","You have promised to meet Njal by the harbour in the evening, when the moon is full."],["ho_moon_done","The seal folk danced, and Njal was there at last. He rows out at every full moon now."]]}]
# ---------------------------------------------------------------- when the years go by
for x in TK["leif"]["greet"]+TK["leif"]["topics"]: x["needs"]["yrs"]=["leif",0,3]
TK["leif"]["greet"]+=[
 G("Leif has soot on his nose and has grown out of his trousers again. \"Have we got anything to eat?\" he asks, with his head in the food chest. He has not asked if he may for a long time.",yrs=["leif",4,8]),
 G("Leif ducks under the door frame, as he has to do now. He puts a new iron hook on the table, as if it was nothing. \"You said that the old one was loose,\" he says.",yrs=["leif",9,99])]
TK["leif"]["topics"]+=[
 T("le4","Ask him how it is going at the smithy","\"I made a nail today,\" says Leif, \"and Hroar did not swear at it. He looked at it for a long time, and then he swore at the hammer.\" He puts the nail on the table in front of you. It is a very good nail. You are allowed to keep it.",n={"yrs":["leif",4,8]},fx={"people":b("leif",8)}),
 T("le5","Ask him if he still remembers the first winter","\"I remember that I counted the bread,\" says Leif. \"I had to know how much there was, in case it came to an end.\" He turns the cup around between his big hands. \"I do not know when I stopped. That is the best thing about it. I did not notice.\"",n={"yrs":["leif",9,99]},fx={"people":b("leif",10)})]
for x in TK["drifa"]["topics"][:3]: x["needs"].setdefault("not_flags",[]).append("ho_drifa_free")
TK["drifa"]["greet"]+=[G("Drifa is sitting in the middle of the bench, in the best seat. She pays for her own ale these days, and she puts the silver on the table with a small bang each time, only to hear the sound.",flags=["ho_drifa_free"])]
for x in TK["drifa"]["topics"][:2]: x["needs"]["not_flags"].append("ta_drifa_saddle")
# after the ladle: she sold Kormak's saddle back to him, so she needs less
TK["drifa"]["topics"]+=[T("dr6","Ask how much silver she still needs now","\"Six pieces,\" she says at once. \"Kormak\'s saddle was worth five. He bought it before he had put it down.\" She holds up six fingers behind her drum, where only you can see them. \"I can count them on my HANDS now,\" says Drifa.",n={"flags":["ta_drifa_saddle"],"not_flags":["ho_drifa_free","ho_drifa_silver"]},fx={"people":b("drifa",10)}),
 T("dr7","Ask how much silver she still needs now","\"Three,\" says Drifa. She has to say it again. \"Three. One night with you, one saddle from Kormak, and six years of small change.\" She taps three beats on the edge of the drum, and then she puts her hand flat over it, as if she was afraid that it would run away.",n={"flags":["ta_drifa_saddle","ho_drifa_silver"],"not_flags":["ho_drifa_free"]},fx={"people":b("drifa",10)}),
 T("dr8","Pay her 3 silver to play for you","She looks at the silver in your hand and does not take it. \"I do not want to be bought free,\" she says. \"I want to buy myself.\" \"Then play for me,\" you say. \"I am paying for a whole evening.\"\n\nAnd she plays, just for you, until the roof is dancing. \"Three left,\" she says when she is done, and closes her hand around the silver.",n={"silver":3,"heard":["dr6"],"flags":["ta_drifa_saddle"],"not_flags":["ho_drifa_free","ho_drifa_silver"]},fx={"silver":-3,"people":b("drifa",20),"flags":["ho_drifa_silver"],"xp":15})]
TK["drifa"]["topics"]+=[T("dr5","Ask her how it feels to be free","\"Tiring,\" says Drifa. \"I have to decide everything myself. Yesterday I stood in front of two cheeses until it got dark.\" She laughs, and then she looks down at her hands. \"I took them both,\" she says.",n={"flags":["ho_drifa_free"]},fx={"people":b("drifa",10)})]
TK["alva"]["greet"]+=[G("Alva is carrying six cups, and Ubbe is walking behind her with a broom, for safety. \"My husband,\" says Alva, and she rolls her eyes and blushes at the same time.",flags=["ho_au2"])]
FACTS={"torgrim_praise":"Torgrim hates praise from people who know nothing about ships. Ask him something real.","torgrim_son":"Torgrim's son Eirik drowned eleven years ago. Nobody dares to say his name.","ylva_secret":"Ylva helped her brother push the boat out. She has never told her father.","oddveig_signy":"Oddveig is tired of people who are sorry. Her daughter Signy laughed loudly. Ask about that.","oddveig_shawl":"Signy made a grey shawl. Her mother has never seen it.","asa_stone":"Asa, from your family, raised nine children who were not her own, in your house."}
for s in A:
    q=s["needs"]
    s.pop("season_set",None)
    if s["id"]=="ho_child": q["flags"]=[x for x in q["flags"] if x!="ho_winter_done"]
    for st_ in s["steps"].values():
        for h in st_["choices"]+[h for a in st_.get("alt",[]) for h in a.get("choices",[])]:
            for r in(h["win"],h["lose"]):
                if r: r["effects"].pop("days",0);r["effects"].pop("season",0)
    if "needs_season" in q: q["season"]=q.pop("needs_season")
FACTS.update(FACTS_NEW)
d={"pack":"hearth","version":1,"town":{"talks":TK,"nights":NIGHTS,"news":NEWS,"quests":QUESTS,"name":"Alder Bay","start":"ho_start","places":PL,"facts":FACTS,"guest_pack":{"pack":"tosteadmired","where":{"hall":"hall","village":"well","farm":"home","forest":"forest"},"who":"toste"}},"scenes":A}
json.dump(d,open('/mnt/project-files/dnd-spill/design/scenes/hearth.json','w'),ensure_ascii=False,indent=1)
n=sum(len((x.get("text") or "").split()) for t in TK.values() for x in t["greet"]+t["topics"])+sum(len(x.split()) for s in A for t in s["steps"].values() for x in [t["text"]]+[r["text"] for h in t["choices"] for r in(h["win"],h["lose"]) if r])
print(len(A),'scenes',n,'words')
