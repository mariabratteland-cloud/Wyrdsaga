"""Life with Toste after the wedding (six scenes + talks) -> hearth4.json. Written by Claude, 28 December 2026."""
import json
R='/mnt/project-files/dnd-spill/design/scenes/'
TOSTE={"id":"toste","name":"Toste Fjallsmed","gender":"man","age":"ancient","being":"enigma","role":"Wandering singer from the old Swedish lands in the east. Your husband.","wish":"Something that is truly his own, and somebody to sing for.","flaw":"Hides when he should speak."}
def who(i,name,g,age,role,wish,flaw,pic): return {"id":i,"name":name,"gender":g,"age":age,"being":"human","role":role,"wish":wish,"flaw":flaw,"pic":pic}
def fx(bond=0,flags=(),**k):
    e=dict(k); 
    if bond: e["people"]=[{"id":"toste","bond":bond}]+e.get("people",[])
    if flags: e["flags"]=list(flags)
    return e
def c(t,k,win,e,next=None,roll=None,lose=None,le=None,ln=None,req=None):
    return {"t":t,"k":k,"req":req,"roll":{"stat":roll[0],"dc":roll[1]} if roll else None,"win":{"text":win,"effects":e,"next":next},"lose":{"text":lose,"effects":le or {},"next":ln if ln!=None else None} if roll else None}
def st(text,pic,ch,day=True,f=None):
    s={"text":text,"choices":ch,"pic":pic,"day":day}
    if f: s["fx"]=f
    return s
def sc(i,title,label,at,time,cast,start,steps,flags=(),**needs):
    return {"id":i,"title":title,"label":label,"k":"talk","at":at,"who":"toste","repeat":False,"adult":True,"where":["village"],"season":[],"time":[time],"needs":{"flags":["ho_married","ho_spouse_toste",*flags],"not_flags":[i+"_done"],"state":[],"min_age":18,**needs},"cast":[TOSTE,*cast],"start":start,"steps":steps}

ragn=who("ragnfrid","Ragnfrid","woman",71,"A farmer's widow from six days away. She walks with a stick and misses nothing.","Hear the end of one song again.","Asks a question until she gets an answer.","a3_3")
s1=sc("ho_tl_song","You Have Not Changed","An old woman at the gate is asking for Toste","home","midday",[ragn],"gate",{
"gate":st("""Toste is chopping wood in the yard when an old woman stops at your gate. She leans on her stick and gets her breath back. Toste looks up. The next moment he is on his knees behind the goat, with the axe still in his hand.

"Good day," the old woman says to you. "My name is Ragnfrid. I have walked for six days. I am looking for a singer with a crooked nose. He sang at my wedding, fifty years ago. He is either dead or very, very old, but people told me to ask here."

Then the goat walks away.

Ragnfrid looks at the man on his knees. She looks at his nose, and at his fair braids, and at the hands that do not have one old spot on them. All the colour leaves her face. "You look just like him," she says slowly. "How can you look just like him?"

Toste opens his mouth and shuts it again. Then he looks at you, the way a man looks at the shore when his boat is full of water.""","p1_2",[
 c("Tell her that Toste is the singer's grandson","talk","""\"His grandson," you say, as if you had said it a hundred times. "Everybody says so. It is the nose."

"The poor family," says Ragnfrid, and the colour comes back to her cheeks. Toste gets up and brushes the straw off his knees. "Grandfather talked about your wedding," he says carefully. "He said that the pork was very good." You take her bundle and lead her in to the fire. Behind her back, Toste takes your hand and squeezes it so hard that it hurts.""",fx(8,xp=15),"soup",("CHA",12),"""\"His grandson," you say. But you look at Toste while you say it, and Toste looks at the sky.

Ragnfrid has raised five children, and she knows what a lie looks like. She does not say so. "Is that so?" she says, and puts her stick over the gate so that you can help her across. "Then he can carry my bundle, the grandson. My husband always said that the singer was too lazy to carry anything." Toste carries it. His ears are bright red.""",fx(4),"soup"),
 c("Invite her in to eat, and let Toste choose what he wants to say","do","""\"You have walked for six days," you say. "Come in and sit down. The answer will still be here when you have eaten."

She lets you take her arm. Her hand is shaking, and you can feel that she is more tired than she wants to show. Toste comes after you with the bundle. He has got straw in his hair. In the doorway he bends down to your ear. "Thank you," he whispers. "I have never been given time to think before. Usually I just run." """.strip(),fx(12,xp=10),"soup"),
 c("Look closely at her, to see if she is angry or afraid","exp","""She is holding her stick hard, but her feet are pointing at the gate, not away from it. This is not somebody who wants to run and tell the neighbours. Her eyes are wet. She has come here hoping for something, and she is afraid that she has come too late.

"He is not in trouble with you, is he?" you ask. "In trouble?" says Ragnfrid. "He made my husband laugh so hard that he fell off the bench at his own wedding. I have come to say thank you." Toste slowly puts down the axe. You take her in to the fire.""",fx(8,["ho_tl_thanks"],xp=20),"soup",("PER",12),"""You look so hard at her that she notices. "Is there something wrong with my face?" she asks. "It is seventy-one years old. It has done its best."

You say sorry, and Toste laughs before he can stop himself. Ragnfrid turns her head at once. "That laugh," she says. For a while nobody says anything. Then you do the only thing that you can think of, and ask if she would like some soup.""",fx(3),"soup")]),
"soup":st("""Ragnfrid eats two bowls of soup by your fire. Then she tells you why she has come.

Her husband was called Audun, and he died this spring. At their wedding, a stranger with a crooked nose sang a song about a troll who wants to get married, but cannot find anybody with enough teeth. Audun laughed until he fell off the bench. After that he sang the song every single day for fifty years, in the cowshed, in the boat and in bed. But he never learned the last verse. He always stopped at the same place and said: "It was so good, how it ended. If only I could remember it."

"The night he died, he asked me how it ended," says Ragnfrid. "And I did not know." She wipes her nose with the back of her hand. "I thought that if I found out, I could go to the grave and tell him."

It is quiet. Toste is sitting with his hands between his knees. He knows the last verse. You can see it on him. But if he sings now, with that voice, she will know who he is. There is only one voice like that.""","p1_1",[
 c("Take his hand and tell him that she should hear the end","talk","""Toste looks at your hand. Then he starts to sing. He sings the whole song, from the first tooth. At the place where Audun fell off the bench, Ragnfrid laughs out loud, and then she puts both hands over her mouth and cries, and she laughs through that too.

Then comes the last verse. The troll finds a wife who has no teeth at all, and they share his. Ragnfrid closes her eyes and says the words after him, to be sure that she has got them. She does not ask Toste anything. But when he has finished, she strokes his cheek, as one does with a boy. "He has kept well, that singer," she says, and she does not even blink.""",fx(16,["ho_tl_song_sung"],xp=20),"night"),
 c("Take Toste outside and ask him what he is afraid of","exp","""He stands with his back against the wall of the cowshed. "First they are surprised," he says. "That is the nice part. Then they start to count years. Then they become quiet when I come in. And then, one night, there is somebody at the door with a torch." He tries to smile. "I have left eleven villages in that way. I liked all of them. But I have never had a house before. I have never had you."

"If somebody comes with a torch, they have to get past me first," you say. "And Bergny." He thinks about Bergny, and he has to laugh. Then he dries his face, goes in, and sings the song for Ragnfrid from beginning to end. She learns the last verse by heart, and she does not ask him one single question.""",fx(20,["ho_tl_song_sung","ho_tl_eleven"],xp=20),"night"),
 c("Ask her to promise that she will keep what she hears to herself","talk","""You tell her that some songs come with a price. "Whoever hears the end must not say who sang it."

Ragnfrid looks from you to Toste, and you see that she understands much more than you have said. She takes Audun's old wooden cup out of her bundle and puts her hand on it. "I swear it on this," she says. "He drank from it every day, so it is the most holy thing I own." Then Toste sings. When he comes to the last verse, she drums the beat on the cup with her fingers.""",fx(14,["ho_tl_song_sung"],xp=20),"night",("WIS",12),"""\"I cannot promise that," says Ragnfrid honestly. "I talk in my sleep. I have told the whole village about my brother's debts." She thinks about it. "But I am seventy-one, and last winter I said that I had seen a cow fly. Nobody believes me any more. It is very restful."

Toste begins to laugh. He laughs until he has to hold on to the table, and then he sings the song for her, every verse of it. If there is one person in the world who can be trusted with a secret, it must be somebody whom nobody believes.""",fx(12,["ho_tl_song_sung"],xp=10),"night")],True,"fire"),
"night":st("""Ragnfrid sleeps in your best bed that night. In the morning she sets out for home, with bread in her bundle and the last verse in her head. You both stand at the gate until you cannot see her any more.

Toste does not go in. He is holding a wooden cup. She has left it on the bench, with a dried flower in it.

"She was twenty-one," he says. "She had flowers in her hair, and she danced so hard that she lost a shoe. I sang one song and ate a lot of pork, and then I walked on. For me it is almost as if it was last summer." He turns the cup around in his hands. "And they had a whole life while I was walking. Five children. Fifty years. He sang my song in the cowshed." He looks at you, and his eyes are shining. "I always thought that I was the lucky one."

A cold wind comes up from the bay. He moves a little, so that he is standing between you and the wind. He probably does not know that he does it.""","p1_2",[
 c("Kiss him, and say that now it is his turn to have a whole life","talk","""You kiss him by the gate, in the middle of the morning, where the whole village can see it. He tastes of bread. Somebody down on the road whistles. For once, Toste does not turn red.

"A whole life," he says against your forehead. "Then I must learn to be cross about the weather. And have a favourite place at the table." He thinks. "I already have one, if I am honest. It is the one beside you." That evening he puts Audun's cup on the shelf next to yours, and from that day he drinks from it every morning.""",{**fx(18,["ho_tl_song_done","ho_tl_cup"]),"romance":"toste"}),
 c("Ask him if he knows why he does not grow old","exp","""He could have made a joke. You see him look for one, and then put it away again. "No," he says. "I have asked. I have asked wise women, and a very old stone, and once a god, I think, but he was drunk. One of them told me that it can be shared. None of them could tell me why I have got it."

He puts his arm around you. "I used to lie awake and wonder about it," he says. "Now I lie awake because you steal the blanket. That is much better." More than that you never get to know. But he told you the truth, and he stayed where he was while he did it.""",fx(18,["ho_tl_song_done","ho_tl_cup"],xp=15)),
 c("Ask him to teach you the troll song, so that somebody else knows the end","do","""He teaches it to you on the way back to the house, and then over the washing-up, and then in bed, until your aunt bangs on the wall with a ladle. You sing one half of the troll each. You get to be the one with the teeth.

"Now there are three of us who know it," says Toste in the dark. "You and me and Ragnfrid." After a while he says: "In five days there will be four." You think about an old woman beside a grave, a long way off, singing about a troll. And you hope that it was so good, how it ended.""",fx(16,["ho_tl_song_done","ho_tl_cup","ho_tl_troll"],xp=15))])})

hall=who("hallbjorn","Hallbjorn","man",58,"A farmer from the other side of the hill. Has not slept well for a long time.","One night without knocking.","Waits thirty years before he says sorry.","a4_1")
s2=sc("ho_tl_graves","A Nice Night for Graves","Toste has packed a basket and will not say why","mound","evening",[hall],"basket",{
"basket":st("""Toste has asked you to put on warm clothes. He carries a basket, a blanket and a small lamp, and he is so pleased with himself that he hums. "Other people go and look at the sunset," he says. "Anybody can do that. I am going to show you my favourite place."

His favourite place is the graves behind the old green mound. There are nine of them, low and round, with grass on top. He spreads the blanket between the two biggest ones, close to the end of the row, and takes out bread, smoked fish and a honey cake that is only a little bit flat. "It is so nice here," he says. "Good neighbours. Very quiet." He lifts his cup to the nearest grave. "Good evening," he says politely. You eat, and the stars come out, and you have to admit that it is a rather nice place.

Then you hear it. Scrape. Scrape. It is coming from the last grave in the row. It is the sound of a spade.

Toste stops chewing. His eyes become big and happy. "Either somebody is trying to get in," he whispers, "or somebody is trying to get out." """.strip(),"p7_2",[
 c("Creep closer through the long grass together","do","""You blow out the lamp and creep on your knees through the wet grass. Toste is right behind you. You can hear that he is trying not to laugh out loud from pure joy.

Behind the last grave you see a grey-haired man with a spade. He has dug a hole in the side of the mound, as big as a bucket. But he is not taking anything out. He is on his knees with something shiny in his hand, and he is crying. A twig breaks under Toste's foot. The man turns around, but by then you are so close that he has nowhere to run.""",fx(8,xp=20),"ring",("DEX",12),"""You creep forward very quietly. Toste does not. He puts his knee in the honey cake, slides, and rolls straight into the back of your legs. You land hard on a stone. Toste goes on down the side of the grave with a long "Oooh".

The man with the spade gives a scream that they must have heard in the harbour. He thinks that the dead have come for him. When he sees that it is only two people, one of them with cake on his trousers, his legs give way under him, and he sits down in the grass. There is something shiny in his hand.""",fx(6,hp=-1),"ring"),
 c("Ask Toste to use his very worst voice","talk","""\"May I?" says Toste. He has been waiting his whole life for somebody to ask him that. He stands up behind the biggest grave, fills his chest with air, and speaks in a voice that seems to come up through the ground: "WHO IS DIGGING ON MY ROOF?"

Even you get cold all the way down your back, and you know that he has fish in his beard. There is a crash. When you come running, a grey-haired man is lying flat on his stomach with his arms over his head. "Take it!" he cries. "Take it back! I never wanted it!" In his hand he is holding something shiny.""",fx(14,["ho_tl_voice"],xp=20),"ring",("CHA",12),"""\"May I?" says Toste happily. He stands up, fills his chest with air and opens his mouth. But he still has bread in it. What comes out is mostly coughing. You have to hit him on the back three times.

"Is somebody ill?" asks a voice in the dark. A grey-haired man comes around the grave with a spade in his hand. He looks more worried than dangerous. Then he remembers where he is and what he is doing, and he hides his other hand behind his back.""",fx(8),"ring"),
 c("Say good evening, and ask if they need help","talk","""\"Good evening," you say loudly into the dark. "Do you need any help?"

The digging stops. "That depends," says a thin voice after a while. "Are you alive?" Toste leans over to you. "That is a very good question to ask," he whispers with respect. You say that you are, both of you, and that you have cake. A grey-haired man comes slowly out from behind the last grave. He has a spade in one hand and something shiny in the other, and he looks like somebody who has not slept for years.""",fx(8,xp=10),"ring")],False),
"ring":st("""The man is called Hallbjorn, and he has a farm on the other side of the hill. The shiny thing is an arm ring of silver, as thick as a finger. He holds it out from his body, as if it was a snake.

"I took it out of there when I was twenty-eight," he says. "My cows were dying, and I needed the silver. But I never dared to sell it. And ever since then, there has been knocking on my floor. From below. Every night, three knocks. For thirty years." He swallows. "I only want to give it back."

He puts his arm into the hole, all the way up to the shoulder, to lay the ring down where he found it. Then he stops. His face becomes completely white.

"Somebody has taken hold of it," he says. "Somebody has taken hold of my hand."

From inside the grave you hear three slow knocks. Toste is not laughing any more. He puts his hand flat on the grass and listens. "She is not angry," he says quietly. "But she has waited for a long time." """.strip(),"p7_2",[
 c("Take hold of Hallbjorn and pull with all your strength","do","""You put both arms around Hallbjorn's waist, set your feet against the grave and pull. At first nothing happens. Then there is a sigh from inside, like wind in an empty jug, and all three of you fall backwards into the honey cake.

Hallbjorn holds up his hand. It is whole. It is only ice cold, and around his wrist there are four thin marks, like those of small fingers. The ring is gone. You fill the hole with earth and stones, and nobody has to be asked to hurry. When you have finished, it is so quiet that you can hear the sea.""",fx(10,["ho_tl_ring"],xp=25),"home",("STR",12),"""You pull until you see stars. The one on the other side pulls too. For a moment it goes back and forth, as when children fight over a rope. Then something gives way, and you hit your shoulder on a stone.

It was Hallbjorn's sleeve. It is gone, together with the ring and one of his good gloves. "She can have them," says Hallbjorn. "She can have the other one too." He pulls it off and drops it into the hole, and then you fill it with earth as fast as you can.""",fx(8,["ho_tl_ring"],hp=-3),"home"),
 c("Tell Hallbjorn that he has to say it out loud","talk","""\"You have given it back," you say. "But you have not said it."

Hallbjorn shuts his eyes. "I am sorry," he says into the dark hole. "You were dead and could not stop me. That is why I dared to do it. It was a bad thing to do." He is crying so much that it is hard to hear the words. "I have put out food for you every Yule since then. I never dared to tell my wife who it was for."

It is quiet for a long time. Then he pulls out his arm, quite easily. The hand is empty and cold. On the back of it lies one small white flower, of the kind that only grows in spring.""",fx(12,["ho_tl_ring","ho_tl_sorry"],xp=20),"home"),
 c("Ask Toste to sing for the one who is lying there","talk","""Toste lies down on his stomach in the grass, with his mouth close to the hole. He sings a very old song, in words so old that you only understand a few of them. It is about a girl who is walking home through the snow, and there is a light in every window.

After the second verse, Hallbjorn draws in his breath. "She let go," he whispers. He takes out his arm. Toste sings to the end anyway. "One does not stop in the middle," he says afterwards. "That would be rude." When you lay the last stone in place, you hear something from below. It is not knocking. It sounds like somebody who is humming.""",fx(16,["ho_tl_ring","ho_tl_hum"],xp=20),"home")],False),
"home":st("""Together you put back the last of the earth and the stones, and Hallbjorn smooths the grass with both hands. Then he thanks you and goes home over the hill. After a while you hear him whistle. He has probably not done that for thirty years.

You and Toste sit down on the blanket again. There is not much left of the cake. He puts half the blanket around you, and you feel that he is shaking a little. "Were you afraid?" you ask. "Terribly," says Toste. "Was it not wonderful?"

He looks out over the nine small graves. "People think that I like this because I like death," he says. "It is not that. It is that somebody lies here who laughed, and burned the porridge, and lost a shoe. And nobody says good evening to them any more." He blows a leaf off the nearest one. "It costs so little to say good evening."

Then he looks at you from the side, and suddenly he looks shy. "Was it a stupid idea, to take you here? You may say so. I also know a place with a sunset." """.strip(),"p7_2",[
 c("Tell him that this was the best evening you have had for a long time","talk","""He becomes so happy that he does not know where to look, so he looks at the grave. "Did you hear that?" he says to it. Then he pulls you down on the blanket beside him. He shows you a star that he has given your name. He has forgotten which one it was, so he gives you three.

You walk home hand in hand in the dark. At the edge of the field Toste turns around and lifts his cap. You do it too. You are almost sure that it is only the wind that answers.""",{**fx(18,["ho_tl_graves_done","ho_tl_date"]),"romance":"toste"}),
 c("Go around to all nine graves with him, and say good evening","do","""You take the lamp and go from one to the next. Toste gives each of them a name, since nobody remembers the real ones: the one who laughed, the one who sang out of tune, the one who always came too late. You get to choose the last three.

At the ninth grave, where Hallbjorn has been digging, there is already something lying on the stones. It is a crumb of honey cake, on a leaf. Neither of you has put it there. You look at each other, and then you walk home quite fast.""",fx(16,["ho_tl_graves_done","ho_tl_nine"],xp=15)),
 c("Say that next time you would like to see the sunset","talk","""\"That is fair," says Toste. "You have been very brave. You have earned a sunset." He carries the basket all the way home and gives you the last piece of cake, the one that nobody has sat on.

He keeps his promise. Three days later he takes you up on the hill in the evening, and the sky turns red and gold over the bay. "It is beautiful," he says after a while. He looks at the stones around you. "Did you know that there is somebody lying under here too?" You push him off the blanket.""",fx(12,["ho_tl_graves_done","ho_tl_sunset"]))],False)})

thor=who("thorgils","Thorgils","man",49,"A rich captain from the west. He has a big ship, a big purse and a nose that somebody has sat on.","Hear one voice that is like his own.","Pays for everything, so that he does not have to ask.","a5_4")
s3=sc("ho_tl_cold","The Night He Sounded Like Everybody Else","Toste is standing behind the hall and looks desperate","hall","evening",[thor],"back",{
"back":st("""The hall is so full tonight that people are sitting on the woodpile. A captain called Thorgils has sailed for four days to hear the singer with the strange voice, the one who always sounds as if he has a cold. He has promised twenty pieces of silver for one song. That is a new roof.

You find Toste behind the hall, with his forehead against the wall. "Something terrible has happened," he says.

You stare at him. The voice is clear, soft and deep, like that of a hero in a saga. It is the most beautiful speaking voice you have ever heard. It is completely wrong.

"I have caught a cold," says Toste with his golden voice. "A real one. And now my nose is so blocked that it has gone all the way around, and I sound like everybody else." He takes hold of your shoulders. "I sound HANDSOME," he says in despair. "Nobody is going to pay for that!"

Inside, they begin to bang their cups on the tables.""","p2_1",[
 c("Put a mask on him, and say that he is Toste's cousin","adv","""You find an old goat mask in the storeroom and tie it on his head. Then you walk into the hall and hold up your hand. "Toste is on his way," you say. "But first you are lucky enough to hear his cousin. He is prettier, but he is not so clever."

The hall roars with laughter. The goat bows. He sings a love song with that golden voice, and an old woman by the door has to sit down. People are already asking if the cousin is married. "Very," says the goat, and looks straight at you.""",fx(10,xp=20),"sneeze",("CHA",12),"""You find a goat mask and tie it on his head. "This is Toste's cousin!" you shout. Unfortunately, you have tied it on back to front. The cousin walks straight into a pillar, says "Oh, I am sorry" to it, and gets a big hand.

"He says sorry to things, exactly like Toste," says somebody at the front. "It must run in the family," you say quickly. The goat feels his way forward to the high seat and starts to sing.""",fx(6),"sneeze"),
 c("Sing yourself, while Toste stands in front and moves his mouth","do","""You crawl under the table that Toste is standing on, pinch your nose and sing as crookedly as you can. Above you, Toste opens and shuts his mouth. He waves his arms so much that nobody looks at his lips.

It goes unbelievably well. You sing the first verse, and the hall sings along. In the second verse a dog comes in under the table and starts to lick your ear. You go on singing. It becomes a very special verse, and people say afterwards that they had never heard so much feeling in it.""",fx(12,xp=25),"sneeze",("DEX",12),"""You crawl under the table, pinch your nose and sing. Above you, Toste moves his mouth. But you do not agree about which song it is. You sing about a troll, and he has his hands on his heart and is dying in battle.

"How strange," says a man at the front. "I can hear him with my knees." You have already begun on the second verse, and it is too late to change anything. Toste tries to die a little more like a troll.""",fx(8),"sneeze"),
 c("Try to open his nose with onions and hot steam","exp","""In the cookhouse you boil onions, mustard and seaweed in a pot. Toste puts his head over it with a cloth on top. "I can see my grandmother," he says from inside.

It helps. When he lifts his head, he is as red as a boiled crab, and one side of his nose is open. "Say something," you say. "Something," says Toste. It sounds half golden and half cold, like two men who are fighting in a sack. "It must be good enough," you say, and push him in through the door.""",fx(9,xp=20),"sneeze",("INT",12),"""In the cookhouse you boil onions, mustard and seaweed in a pot. You take a little too much of the mustard. Toste puts his head over the steam, and then he runs out and puts his whole head in the water barrel.

"Did it help?" you ask, when he comes up again. Tears are running down his cheeks. "I cannot feel my face," he says, just as golden as before. There is nothing to be done about it. You dry him as well as you can, and push him in through the door.""",fx(5),"sneeze")],False,"fire"),
"sneeze":st("""It goes well right up to the last verse. Then Toste gets a strange look on his face. He lifts one finger. His whole body leans slowly backwards.

He sneezes. It is the biggest sneeze that anybody in Alder Bay has ever heard. Two lamps go out. A bowl of soup flies off the table and lands upside down on a merchant. Then it is completely quiet.

Captain Thorgils stands up. He is as broad as a door, and his nose is flat and crooked, as if somebody had once sat on it. He walks across the floor until he stands right in front of you both. "I promised twenty pieces of silver for a voice," he says. "I have sailed for four days. And that," he points at Toste, "was not it."

You notice something now. Thorgils has a cold too. No, it is not a cold. He sounds exactly as Toste usually does: thick and strange, as if the words had to climb over something to get out. And he keeps one hand in front of his mouth while he is speaking.""","p2_1",[
 c("Tell him the truth, all of it","talk","""You tell him about the cold, and about the golden voice, and about everything that the two of you tried before the sneeze. You do not hide anything. By the time you have finished, half the hall is lying across the tables with laughter.

Thorgils is not laughing. "You have caught a cold," he says slowly to Toste, "and you are unhappy because you sound like other people?" Toste nods. "I have been unhappy my whole life because I do not," says Thorgils. And then the big man sits down heavily on the bench beside him, and takes his hand away from his mouth.""",fx(12,["ho_tl_truth"],xp=15),"captain"),
 c("Let the whole hall hold their noses and sing the song like Toste","adv","""\"He has given his voice away tonight," you shout. "So now we have to do it for him! Everybody take hold of your noses!"

A hundred people pinch their noses and sing. It is the most horrible sound that you have ever heard. The dogs run out. Toste stands on the table and beats time, with tears running down his cheeks. And in the middle of the noise you hear one man who does not need to hold his nose at all. Thorgils is singing with his whole chest, and he has forgotten to hide his mouth.""",fx(16,["ho_tl_noses"],xp=25,renown=4),"captain",("CHA",13),"""\"Everybody hold your noses and sing!" you shout. Nobody does. They look at you, and then at each other. It is a very long moment.

Then somebody begins to sing, thick and out of tune, all alone. It is Captain Thorgils. He looks just as surprised as everybody else. He has not even touched his nose. Toste sings with him, golden and clear, and they sound so strange together that people begin to clap.""",fx(10,["ho_tl_noses"]),"captain"),
 c("Ask Thorgils quietly why this voice means so much to him","exp","""You move closer, so that only he can hear you. "You could have heard good singers at home," you say. "Why just him?"

He looks at the floor. "Because somebody told me that there was a man who sounded like me," he says at last, "and that people liked to listen to him." He has fifty men on his ship. None of them knows that he can sing. He has never dared to try. You look at Toste. Toste has heard it all, and he moves over, so that there is room for one more on the bench.""",fx(12,["ho_tl_truth"],xp=20),"captain")],False,"fire"),
"captain":st("""Most people have gone home. The fire in the hall has burned down, and Thorgils and Toste are still sitting there with their heads together. They have been comparing noses.

"Horse," says Thorgils, and points at his. "Boots," says Toste, and points at his own. "Did you cry?" asks Thorgils. "Like a pig," says Toste. They drink to that.

Then Thorgils puts a purse on the table in front of you. It is heavy. "Twenty pieces, as I promised," he says. "I did not get the voice. But I got something else, and I do not know what to call it." He scratches his neck. "I have one question. Do you think that a man could learn to sing, when he is forty-nine and sounds like this?"

Toste looks at the purse. You can see that he is thinking about the hole in the roof, the one that he has mended three times. But he does not touch it. He looks at you.""","p2_1",[
 c("Take the silver. You did work for it, after all","do","""\"The song was a disaster," you say. "But the sneeze was worth twenty on its own." Thorgils laughs so that the benches shake, and pushes the purse over to you.

Toste gives him singing lessons for two days, down on the pier. The gulls move to the other side of the bay. When the ship sails out, you can hear the captain sing all the way to the outermost rock, thick and crooked and loud. His fifty men are singing along. A week later you have a roof that does not leak.""",fx(10,["ho_tl_cold_done","ho_tl_roof"],silver=20)),
 c("Take half of it, and ask him to come back and sing with Toste","talk","""You count out ten pieces and push the rest back. "Those are for the next time," you say. "Then there will be two of you, and people will have to pay double."

Thorgils does not answer. He turns the purse around in his hands, and then he suddenly has to go outside and look at the weather. The ship sails in the morning. On the bench outside your door there is a small whistle of walrus ivory, and a message carved on a stick: I HAVE STARTED TO PRACTISE. THE CREW IS SUFFERING.""",fx(14,["ho_tl_cold_done","ho_tl_friend"],silver=10,renown=3)),
 c("Give it all back. He only needed somebody who sounded like him","adv","""You push the purse back across the table. Toste lets out his breath, as if he had been holding it. "Thank you," he says quietly in your ear. "I could not have slept under that roof."

Thorgils sits still for a long time. Then he takes the thick wool cloak off his shoulders, a blue one, the best that money can buy, and puts it around both of you. "That is not payment," he says. "That is because it is cold out." When you walk home, Toste sneezes the whole way. In the morning he says "Good morning" to you, crooked and thick and wonderful, and you have never been so glad to hear anything.""",{**fx(20,["ho_tl_cold_done","ho_tl_cloak"],gear_add=["Thorgils' blue wool cloak"]),"romance":"toste"})],False,"fire")})

ket=who("kettil","Kettil","man",44,"Leader of a small company of players. Talks fast, laughs loudly and has forgotten to pay for the cart.","Fill one more barn before the winter.","Only hears a no when it is said three times.","a2_4")
s4=sc("ho_tl_road","Somebody Has to Play the Headless Troll","A painted cart has stopped outside your gate","home","midday",[ket],"cart",{
"cart":st("""A painted cart is standing across the road outside your gate. On the side there is a picture of a troll that is carrying its own head under its arm. A thin man jumps down from it, throws his arms around Toste and lifts him off the ground.

"Toste! You old ghost!" he shouts. "I have looked for you in every ditch from here to the river!" This is Kettil, and he leads a company of players. In two days they are to play for the great market in Reed Bay. Three nights, a full barn, good silver. But last night his singer ran away with a baker. "And nobody can play the headless troll as you can," says Kettil. "Nobody. You had people fainting in rows!"

"No, thank you," says Toste. "I live here now." He says it at once. He smiles, and he goes on smiling, and he starts to straighten some firewood that is already straight.

He said it a little too fast. Kettil did not hear it. But you did.""","p1_2",[
 c("Look at Toste's hands while he is talking","exp","""He is lining up the firewood. But his fingers are drumming on it, quite softly, and it is not just any beat. It is the walk of the troll: one heavy step, one light. His foot is moving too. He does not know it himself.

He wants to go. He wants it so much that it sticks out of him everywhere. And he has said no, because he thinks that this is what a husband has to say. You ask Kettil to stay for supper and let the horse rest. "One night," you say. "Then you will get your answer." """.strip(),fx(8,["ho_tl_drum"],xp=20),"strap",("PER",12),"""You look at his hands, but he sees it and puts them in his pockets. "What is it?" he asks. "Nothing," you say. "Good," says Toste. "With me either."

You have been married long enough to know what that means. When two people both say that it is nothing, then it is something. You ask Kettil to stay for supper, so that the horse can rest. "One night," you say. "Then you will get your answer." """.strip(),fx(4),"strap"),
 c("Ask Kettil to show you what the troll does","talk","""\"He cannot show you that," says Toste. "He does it all wrong." Kettil pulls his shirt up over his head and starts to stagger around the yard with a cabbage under his arm.

Toste can stand it for about as long as it takes to say it. "No, no, no," he says. "Heavier on the left foot. He is looking for his head, he is not looking for the privy!" Then he takes the cabbage. A moment later the goat has run away, your aunt is screaming from the doorway, and Toste is standing in the middle of the yard without a head, happier than you have seen him for weeks. Kettil looks at you. "You see?" he says.""",fx(12,["ho_tl_drum"],xp=10),"strap"),
 c("Say that Toste has given his answer, and that Kettil should respect it","adv","""Kettil lifts both hands. "I am only asking," he says. "I always ask three times. That was one." He looks at the horse, which is asleep on its feet. "May we stay until the morning? She is no longer young, and neither am I."

You cannot say no to a tired horse. Toste squeezes your shoulder as he walks by. "Thank you," he says. "That was nice of you." But in the evening, when Kettil tells you all about the big barn in Reed Bay, Toste gets up three times to look at a fire that does not need it.""",fx(8),"strap")]),
"strap":st("""You wake up in the night because the place beside you is empty. There is a light in the outer room.

Toste is sitting on the floor with his old travelling pack in his lap. He is mending the strap. When he sees you, he hides the needle, as if you had caught him stealing.

"I am not going anywhere," he says at once. "I only thought that a strap should be whole. In case somebody else needs it." Then his shoulders sink. "That is not true," he says. "I want to go. Only for three nights. I want to stand in the dark in a barn and hear two hundred people hold their breath. And that made me so frightened that I could not sleep."

"Why?" you ask.

"Because that is how it always starts," says Toste. "I mend the strap. I say that I will come back. And I mean it, every time." He looks down at the pack. "I have never once come back to anybody. What if that is just how I am made?" """.strip(),"p1_1",[
 c("Tell him to go, and that you will leave the lamp lit for him","talk","""\"Go," you say. "Frighten them out of their wits. And then you come home and tell me about it." You take the needle from him and sew the last stitches yourself. You sew them tight.

He leaves in the morning, and he turns around four times before he is past the gate. The house becomes very quiet. The first night you put the lamp in the window. The second night too. You lie there listening to every step on the road, and you wonder how many people have lain like this before you.""",fx(16,["ho_tl_lamp"],xp=15),"back"),
 c("Say that you want to come along and see it","adv","""He looks at you as if you had given him the moon on a plate. "Do you want to?" he says. "It is cold. The food is terrible. You sleep in the cart, and Kettil talks in his sleep." You have already found your warm socks.

It is the best journey you have had for a long time. You sit between Toste and Kettil on the cart and learn three rude songs before midday. In the barn in Reed Bay they are one troll short, so you get a tail and a mask. When Toste comes in without his head, two hundred people scream at the same time. You scream too, and you knew that it was going to happen.""",fx(18,["ho_tl_together"],xp=20,silver=6),"barn"),
 c("Be honest, and say that you want him to stay at home this time","talk","""You are afraid that he will be sad. But he puts down the pack, and he looks at you with his mouth open. "Are you asking me to stay?" he says.

"Yes," you say. "This time. I would miss you too much." He is quiet for a long time. "People have asked me to leave," he says at last. "Many times. One of them had a dog with him. But nobody has ever asked me to stay." He laughs, and then he has to dry his eyes on the strap. "I would not give that away for ten barns." """.strip(),fx(16,["ho_tl_asked"],xp=10),"yard")],False,"fire"),
"back":st("""On the third night there is a storm. The rain is beating on the roof, and you have put the lamp in the window again, although nobody in his right mind would be out in this.

You wake up before it is light. There is a sound outside. It is so quiet that you first think that it is the goat. You open the door.

Toste is sitting on the step. He is wet all the way through, he has mud up to his knees, and he is carrying a cabbage with a painted face under his arm.

"It was three nights," you say. "You were not coming until tomorrow."

"We played two," says Toste. His teeth are chattering. "They screamed so beautifully. A big blacksmith fainted. And afterwards everybody went to the ale tent, and I stood there with my cabbage and thought: now I have to go home and tell this to somebody." He looks at the lamp in the window. "The road was under water, so the cart got stuck. So I walked. I came back," he says, as if he had to hear it himself. "I got here a while ago. I did not want to wake you." """.strip(),"p1_1",[
 c("Pull him inside and get him warm","do","""You pull off his boots, put every blanket you own around him, and push him down in front of the fire. He talks the whole time. He tells you about the blacksmith and about the woman who threw a shoe. He plays all the parts himself, in a blanket, with blue lips.

You kiss him in the middle of the shoe. He is ice cold, and he tastes of rain. "I came back," he whispers once more. "Of course you did," you say. In the morning he hangs the pack on the hook behind the door, where the everyday things hang. Not in the corner any more. It is only a bag now.""",{**fx(20,["ho_tl_road_done","ho_tl_came_back"]),"romance":"toste"}),
 c("Ask him how long he has been sitting there","talk","""\"Not long," says Toste. You look at the step. Around him the stone is wet, but the place where he is sitting is completely dry. He has been there since before the rain got heavy.

"I just wanted to look at it," he says. "The lamp. I have walked past so many windows with a light in them. This is the first one that was for me." You sit down beside him in your nightshirt, in the rain, and look at it together. It is a very ordinary lamp. In the end it is your aunt who opens the door, looks at you both and says: "Idiots." She has already put the soup on.""",fx(22,["ho_tl_road_done","ho_tl_came_back"]))],False,"rain"),
"barn":st("""After the last night, you help to roll up the cloths and carry out the benches. Toste carries four at a time. He has always been the one who carries the benches. Kettil counts the silver, gets it wrong, and counts again.

"Listen," he says, and pulls the two of you behind the cart. "There is a bigger barn. By the king's hall. Months of playing on the way there. You two would be my best trolls." He looks from Toste to you. "What do you say?"

Toste does not answer. For once he does not look at his shoes either. He looks at you, and there is no fear in his face. He is only curious about what the two of you are going to say.

Somewhere inside the barn a child is still crying a little, because the troll was so horrible. "Again!" you hear it say to its mother. "I want to see it again!" """.strip(),"p3_1",[
 c("Thank him, but say that you both have a goat to go home to","talk","""\"A goat," says Kettil. "I offer you the king, and you say goat." But he is laughing. "I had to ask. That was three times." He gives you the tail to keep.

You drive home through the birch forest, close together under one blanket. "I thought that it would hurt," says Toste, "to see the cart drive on without me." He listens inside himself. "It did not hurt. I was thinking about whether we have any onions." When you turn in at the gate, the goat is standing on the roof. "There," says Toste, moved. "Somebody has missed us." """.strip(),fx(18,["ho_tl_road_done","ho_tl_came_back"],gear_add=["A troll's tail"])),
 c("Say that he may ask you again next year","adv","""\"Three nights every year," you say. "Reed Bay. And we get to sleep in the bed at the inn, not in the cart." Kettil spits in his hand, and you shake on it. Toste shakes on it too, and then he shakes hands with you, because he has lost count.

On the way home he is quiet for a long time. "One can do that?" he says at last. "Go away, and come home, and go away a little, and come home again?" "People do it all the time," you say. He shakes his head slowly. "And nobody has told me," says Toste. "In all these years." """.strip(),fx(18,["ho_tl_road_done","ho_tl_came_back","ho_tl_autumn"],silver=5))],False),
"yard":st("""In the morning Toste walks out to Kettil and says no once more. This time it is a real one, and Kettil hears it. He sighs, kicks the wheel of the cart and starts to harness the horse.

"But who is going to be the troll?" he says. "I have a boy of nineteen who is afraid of the dark, and an uncle who refuses to take off his head."

Toste stands there and pulls at his braids. He looks at the painted cart, and then at you. You can see that an idea is coming. It begins in his feet.

"They could play here," he says slowly. "Tonight. In our yard. I would only have to walk from the fire to the door." He turns around to you. "I know that I should ask first. I am practising. May we have a headless troll in the yard?" """.strip(),"p1_2",[
 c("Say yes, and invite the whole village","do","""By sunset the yard is so full that people are sitting in the apple tree. When the headless troll comes out of the cowshed, Runolf from the hall throws his ale in the air, and your aunt hits the troll over the shoulders with a broom. It becomes the best part of the whole play.

Afterwards, Toste sits on the step with his head in his lap, the wooden one. He is sweaty and happy, and he has marks from the broom. "I got both," he says. He leans his other head on your shoulder. "I did not know that one was allowed to have both." """.strip(),fx(20,["ho_tl_road_done","ho_tl_yard_play"],renown=5)),
 c("Say yes, if you may play the troll","adv","""Toste looks at you for a long time. "Heavier on the left foot," he says. His voice is thick, and it is not only the nose.

He teaches you all day. When darkness falls, you walk out into the yard with your shirt over your head and a cabbage under your arm. You cannot see anything, but you can hear a whole village draw in its breath. Then somebody screams, high and long. It is Toste. He has taught you every step himself, and he is still sitting in the front row and screaming with joy.""",fx(20,["ho_tl_road_done","ho_tl_yard_play"],xp=25,renown=3))])})

s5=sc("ho_tl_white","One White Hair","Toste has been far too quiet all morning","home","midday",[],"hair",{
"hair":st("""It is Toste who finds it. You have been married for years now. You are sitting on the step in the sun, and he is combing your hair, very badly, while he tells you a story about an eel. Suddenly he stops in the middle of the eel.

"What is it?" you ask.

"Nothing," says Toste. But he does not go on. When you turn around, he is holding one single hair up to the light. It is long and thin, and completely white. It was in your comb.

"But that cannot be," you say. The wind with the gold in it came for both of you. You do not grow older, any more than he does. "No," says Toste. "It cannot." He smiles at you, but his face has lost all its colour. Then he remembers that he has to look at something in the storehouse, and he is gone for the whole morning.

When he comes in for food, you drop the spoon. His hair is white. His beard is white. He is walking bent over, with a stick, and there is a small cloud of dust around him. "Good day, my dear," he says in a shaky voice. "Oh, my back." Your aunt looks at him. Then she looks at the flour barrel. "That was for the bread," she says.""","p1_1",[
 c("Laugh until you have to hold on to the table","talk","""You laugh until you cannot breathe, and Toste looks very pleased. He limps around the table, sits down with a groan, and asks if anybody has seen his teeth. For each step that he takes, he leaves a white cloud behind him. The goat sneezes.

"If you are going to be old, then I want to be old, too," he says. "It is only fair." He is laughing. But when he puts down his stick, you see that his hand is not quite steady.""",fx(12,xp=10),"flour"),
 c("Take the wet cloth and gently wash his face","do","""You do not say anything. You dip the cloth in warm water and wash away the flour, first from his forehead, then from his cheeks. Under it he is just as he always is. Just as he was on your wedding day. Exactly.

He takes hold of your wrist and presses the wet cloth against his cheek. "I wanted to see how it felt," he says. "To look as if I was coming with you." Your aunt takes the bread and goes out, and shuts the door behind her.""",fx(16,xp=10),"flour"),
 c("Ask him what he was really doing in the storehouse all morning","exp","""He draws lines in the flour on the table. "First I was looking for something to do," he says. "Then I sat on a barrel. I sat there for quite a long time." He makes a small face in the flour, with a crooked nose. "I thought that it had stopped working. That I had done it wrong, somehow. And then I thought that if I went in as I was, you would see that I had been crying. So I put some flour on."

He looks up. There are two clean stripes down his white cheeks. He has not noticed them himself.""",fx(16,xp=15),"flour")],True),
"flour":st("""In the evening the two of you are sitting by the fire. Toste has washed, but he still has flour in his ears. The white hair is lying on the table between you, and neither of you likes it.

"I was so sure," he says. "I felt it, when the wind came. I thought: now I will never have to stand there again and look just the same, while somebody that I love does not." He swallows. "If I was wrong, I will stay all the same. I have thought it through. I want to see every one of them. I will hold the stick for you."

Then your aunt comes in with the milk. She sees the hair and picks it up. She holds it close to her eyes, and then she smells it.

"Who has been combing the goat with the good comb?" asks Bergny.

It becomes very quiet. Slowly, from the bottom of his neck and all the way up to his hair, Toste turns red. "She was invited, too," he says in a small voice. "I thought that she ought to look nice for the feast." """.strip(),"p1_1",[
 c("Pull him close, and tell him that the wind has kept its word","talk","""\"It is a goat hair," you say. "You have been crying over the goat since breakfast." You pull him close, and you can feel his whole body let go. He is laughing and crying at the same time, and it sounds like a ship that is leaving the harbour.

"True love," says Toste, when he has got his voice back. "And one goat." He takes your face in his hands and kisses you, slowly and carefully, as if he had all the time in the world. He has. So have you. The next day he makes a small wooden box with a lid in the shape of a goat, and he puts the hair inside. "To remind me," he says.""",{**fx(24,["ho_tl_white_done","ho_tl_box"]),"romance":"toste"}),
 c("Give him the knife, and cut a mark in the doorpost for each of you","do","""You stand with your backs against the doorpost, first you and then him, as one does with children. You cut a line for each of you. "What is it for?" asks Toste. "Every year on this day, we do it again," you say. "Then we can see it with our own eyes. If both of the lines stay where they are, you are not allowed to be afraid any more."

He strokes the two lines with his thumb. "Mine has always been in the same place," he says. "It was a lonely sort of line." He has to go out and look at the stars for a while. When he comes in again, he has a new song in his head. It begins with two marks on a doorpost, and nobody in it goes anywhere.""",fx(24,["ho_tl_white_done","ho_tl_marks"],xp=15)),
 c("Say that you want a new comb","talk","""He stares at you. You think about the eel, and the step in the sun, and all the times he has combed your hair this summer. "Every day?" you ask. "First her, and then me?" Toste does not answer. He does not have to.

Then he begins to laugh, with tears still on his cheeks, the big, thick, crooked laugh that you fell in love with, and you cannot help it, you laugh too, until your aunt goes to bed in protest. You get a new comb the next morning. He has made it himself. The goat gets to keep the old one, and the white hair gets a small wooden box of its own.""",fx(20,["ho_tl_white_done","ho_tl_box"]))],False,"fire")},["ho_true_love"],wed=3)

s6=sc("ho_true_love","It Was Not the Weather","Toste is not in bed",None,"evening",[],"wake",{
"wake":{**st("""You wake up in the middle of the night, and the bed beside you is empty. The door is standing open. Toste is sitting on the step in his shirt, with a blanket around his shoulders. He is turning his ring around and around on his finger.

"I have wanted to give you something ever since we were married," he says, without turning his head. "I have never dared."

You sit down beside him, and he lifts the blanket so that you can get under it. Then he takes your hand, the one with the ring on, and shuts his eyes.

A wind comes over the hill. It is warm, although it is the middle of the night, and it smells of grass and honey. There is something in it that glitters: thousands of small golden grains, like sun on frost. It goes around the two of you, around and around, and nobody else, until your hair is flying. It goes right through you, from the ring and down to the soles of your feet, like the first mouthful of hot soup after a whole day in the snow. And something in you that has been running since the day you were born, quietly, like water under ice, becomes still.

Then the night is dark again. "That," says Toste, "was not the weather." """.strip(),"p1_2",[c("Ask him what it was","talk","""He does not answer at once. A dog is barking down by the harbour. "I do not know how it works," he says slowly. "I only know what I was told." """.strip(),{},"told")],False,"swirl"),
 "alt":[{"flag":"ho_glitter","fx":"","text":"""You wake up in the middle of the night, and the bed beside you is empty. The door is standing open. Toste is sitting on the step in his shirt, with a blanket around his shoulders. He is turning his ring around and around on his finger.

"It was not the weather," he says, without turning his head.

You sit down beside him, and he lifts the blanket so that you can get under it. It is quite still outside. There is no wind at all now, and no gold.

"I have walked through all the weather there is," says Toste. "I have been rained on by fish, once. But that wind on our wedding day, when I gave you the ring, and when you stood so close to me, that was not weather. There is nobody who sells it, and nobody who can call on it." He looks at you quickly, and then he looks at his feet. "They all thought that it was so pretty," he says. "Frost in the sun. And you looked so happy that I did not know how to say it." """.strip(),"choices":[
  c("Say that you felt it too, all the way down to your feet","talk","""\"Something became still," you say. "In here." You put his hand where you mean. "As if something had been running all my life, and now it has sat down."

Toste nods. He nods several times, and he has to dry his nose on the blanket. "Yes," he says. "That is just how it was for me. But I was alone in a field, and it was a very long time ago, and there was nobody there to hold on to." """.strip(),fx(8,xp=10),"told"),
  c("Ask him straight out what it was","talk","""\"I do not know how it works," he says slowly. "I only know what I was told. And I know that I ought to have said it before, and not after. I am good at songs. I am not so good at saying things in the right order." He moves closer under the blanket.""",fx(6,xp=10),"told")]}]},
"told":st("""\"You know how it is with me," says Toste. "I do not grow older. I do not know why, and I have stopped asking. But once, in the east, I met a very old woman who was minding geese. She looked at me for a long time, and then she said: 'What you have got cannot be stolen, and it cannot be bought. But it can be shared. One time, with one person. And only if you love that person more than you love the road.'

"I asked her what it was called. 'It has an old name,' she said. 'People use it for everything now, for honey cakes and for handsome horses. It is called true love.'" He laughs a little. "I thought that she was drunk."

He takes both your hands. His own are shaking. "I have loved the road more than anybody I ever met," he says. "Until you. I wished that you should not have to leave before me. I wished it so hard that I got a headache. And then the wind came.

"You will not grow older now. Not one day, for as long as I do not. But it is not a chain. If you do not want it, you only have to say so, and it will be gone before the sun comes up, and I will love you just as much and count every one of your grey hairs. I am asking you now. Do you want to have all of it, together with me?" """.strip(),"p1_2",[
 c("Say yes, to all the days there are","talk","""\"Yes," you say. "All of them. Also the ones with rain."

He does not say anything. He puts his forehead against yours, and he breathes out, and it sounds as if he had been holding his breath for several hundred years. High above you, where there is no wind, something glitters for a moment and is gone.

You sit there until the sun comes up over the bay. It is the first morning. There is no last one. "Are you hungry?" asks Toste after a while. You are. It turns out that one can live for ever, and still have to have breakfast.""",{**fx(25,["ho_true_love"],xp=30),"romance":"toste","log":"The golden wind came, and you said yes to it. Toste has shared his long life with you. It is called true love, and neither of you will ever grow old."}),
 c("Say yes with a kiss","do","""You take his face between your hands and kiss him, and he understands the answer, because it goes on for a long time. When you let go of him, there is a grain of gold in his beard. It goes out slowly, like a spark.

"Was that a yes?" he asks, to be quite sure. "It was a yes," you say. Toste looks out over the dark bay, and the hills, and the road that goes up between them. He has walked on it for longer than anybody can remember. "Then I will not have to sing the sad ones any more," he says. He thinks about it. "Perhaps one. On the longest night of the year." """.strip(),{**fx(25,["ho_true_love"],xp=30),"romance":"toste","log":"The golden wind came, and you said yes to it. Toste has shared his long life with you. It is called true love, and neither of you will ever grow old."}),
 c("Say yes, and ask him what one does with that much time","exp","""\"I have wondered about that, too," says Toste honestly. "I have had a very great deal of it, and I still burn the porridge." You begin to laugh, and he does, too, and you have to hold the blanket over your mouths so as not to wake your aunt.

"We can learn all the songs," you say. "We can mend the roof." "Eleven times," says Toste. "We can go and see where the geese fly to." He has stopped shaking. "Is that a yes?" he asks. "It is a yes," you say. "But I am making the porridge." He lies down with his head in your lap, right there on the step, the happiest man in the world. He will be for a very long time.""",{**fx(25,["ho_true_love"],xp=30),"log":"The golden wind came, and you said yes to it. Toste has shared his long life with you. It is called true love, and neither of you will ever grow old."}),
 c("Say that you love him, but that you do not want the gift","talk","""\"I love you," you say. "But I want to grow old. I want to have a bad back, and complain about it."

Toste is quiet for a moment. Then he nods. "Thank you for telling me," he says. He takes your hand, and a little gold rises from the ring. It goes around the two of you once, and then it goes back and lies down in his own ring, like a cat that has found its place. And in you, something very small begins to run again, like water under ice.

"Are you sorry?" you ask.

"That I asked you? No." He pulls the blanket around you both. "I should have asked you sooner. It will lie there, if you ever want it. And if you never do, then I will count your grey hairs, and I will give every one of them a name." """.strip(),{**fx(0,["ho_wind_declined"],xp=30),"log":"Toste offered to share his long life with you, and you chose to keep your own years. He is still your husband, and he has promised to give your grey hairs names."})],False)})
s6["needs"]["not_flags"]=["ho_true_love","ho_wind_declined"]

def T(i,t,text,n,bond): return {"id":i,"t":t,"text":text,"needs":{"married":"toste",**n},"effects":{"people":[{"id":"toste","bond":bond}]}}
topics=[
T("ts30","Ask him if he thinks about Ragnfrid","\"Every morning, when I drink from Audun's cup,\" says Toste. He turns it around in his hands. There is a tooth mark on the edge. \"I have sung for thousands of people. I always thought that the songs disappeared when I walked out of the door.\" He strokes the mark with his thumb. \"But it stood there in a cowshed for fifty years and was happy. I wonder where the others are.\"",{"flags":["ho_tl_song_done"]},8),
T("ts31","Ask if he has been to the graves again","\"Only to say good evening,\" says Toste. He looks a little guilty. \"And I took some cake with me. One piece. It was gone in the morning.\" You say that it must have been a fox. \"Of course it was a fox,\" says Toste. \"But it had put the plate back.\"",{"flags":["ho_tl_graves_done"]},7),
T("ts32","Ask him to say something in his handsome voice","\"I do not have it any more,\" says your husband, thick and crooked. \"It went away with the cold, thank the gods.\" You say that you thought it was rather nice. He looks hurt. \"You can have it back at Yule,\" he says at last. \"But then somebody has to pour a bucket of water over me the night before.\"",{"flags":["ho_tl_cold_done"]},8),
T("ts33","Ask him if he misses the road","He really thinks about it. \"I miss the smell of a new place in the morning,\" he says. \"And I miss a cheese that they had by the river.\" He looks at the pack on its hook. \"But when I was on the road, I missed something every day, and I did not know what it was. Now I know.\" He takes a bite of his bread. \"It was a chair,\" says Toste. \"And you. But the chair is also very good.\"",{"flags":["ho_tl_road_done"]},9),
T("ts34","Ask him to show you what is in the goat box","Toste takes down the little box from the shelf and lifts the lid with great care. There lies the white hair. \"The most expensive hair in Alder Bay,\" he says. \"It cost me a whole morning of tears and half a barrel of flour.\" Outside, the goat says something. \"I am not angry with you,\" Toste calls through the hatch. \"You were very beautiful at the feast.\"",{"flags":["ho_tl_white_done","ho_tl_box"]},9),
T("ts35","Stand by the doorpost with him","The two lines are still there, side by side, and you still fit under them, both of you, to a hair. Toste has carved something small beside them while nobody was looking. It is a goat. \"She lives here too,\" he says. He leans his back against the wood and measures with his hand. \"Exactly the same,\" he says. \"You and me.\" It is a thing that he has said about himself many times. It has never before made him laugh.",{"flags":["ho_tl_white_done","ho_tl_marks"]},9),
T("ts36","Ask him to tell you about the woman with the geese","\"She was very small, and very cross,\" says Toste. \"One of the geese had bitten me, and she took its side.\" He rubs his leg, as if it still hurt. \"I have thought about it since. She was old when I met her. But she said that she had been old for as long as she could remember, and that her husband had gone to fetch some water, and would be back soon.\" He becomes quiet. \"There were two cups on the stone beside her,\" he says. \"I did not think of that until now.\"",{"flags":["ho_true_love"]},9),
T("ts38","Ask him if he is sad that you said no to the gift","\"No,\" says Toste. He thinks about it, because you asked him properly. \"I am sad that there will be a last day. But I was always sad about that. Now I am also happy, every morning, before I remember to be anything else.\" He looks at your hair, first on one side and then on the other. \"I have thought of some names,\" he says. \"The first one is going to be called Thorhild.\"",{"flags":["ho_wind_declined"]},8),
{**T("ts39","Tell him that you have changed your mind, and that you want the gift","Toste puts down what he has in his hands. \"You must not do it for my sake,\" he says. \"It is for mine,\" you say. \"I have thought about it for a long time. I want to have all of it, together with you.\" He looks at you until he is quite sure. Then he takes your hand and shuts his eyes.\n\nA warm wind comes in through the door, and it smells of grass and honey, and it is full of gold. It goes around the two of you, around and around, until your hair is flying. Something in you that has been running since the day you were born becomes still. \"It waited,\" says Toste. His voice breaks in the middle. \"I said that it would.\" Outside, the goat sneezes. \"Poor Thorhild,\" he says then. \"Now she will never be born.\"",{"flags":["ho_wind_declined"]},20),"effects":{"people":[{"id":"toste","bond":20}],"flags":["ho_true_love"],"drop":["ho_wind_declined"],"xp":20,"log":"You changed your mind, and the golden wind came back. Toste has shared his long life with you. It is called true love, and neither of you will ever grow old."}},
{**T("ts41","Give him the kiss that you saved on your wedding day","There is nobody here. You have checked. \"Now?\" says Toste. \"Now,\" you say. \"If you want to.\" He puts down what he has in his hands, and he dries them on his tunic, twice. \"I have thought about it every hour,\" he says. \"I have been very brave.\"\n\nIt is a slow kiss, and a little crooked, because of the nose. Nobody claps. Nobody shouts from the hearth. When you open your eyes there is one small golden grain hanging in the air between you, and then it goes out. \"That one was ours,\" says Toste.",{"flags":["ta_kiss_waits"]},10),"effects":{"flags":["ta_first_kiss"],"drop":["ta_kiss_waits"],"romance":"toste","people":[{"id":"toste","bond":10}]}},
T("ts37","Ask him if he can feel any difference","\"Yes,\" says Toste at once. \"Before, when I saw something beautiful, I used to think: remember this. Now I think: I must show you this.\" He stops. \"Or I think: is there any soup left. It is not beautiful all the time.\" He puts his arm around you. \"It used to be so long, all of it,\" he says. \"Now I am afraid that we will not have time for everything.\"",{"flags":["ho_true_love"]},10)]
S=[s1,s2,s3,s4,s5,s6]
for s in S:
    for a in s["steps"].values():
        a["text"]=a["text"].strip()
        for x in a["choices"]:
            for o in (x["win"],x["lose"]):
                if o: o["text"]=o["text"].strip()
# what the story remembers (ChatGPT's own check, report part 2, 28.12)
for s in S:
    if s['id']=='ho_tl_song':
        for w in('win','lose'): s['steps']['gate']['choices'][0][w]['effects'].setdefault('flags',[]).append('ho_tl_grandson')
        w=s['steps']['soup']['choices'][0]['win'];w['effects']['alt']={'flag':'ho_tl_grandson','from':'He has kept well','text':w['text'].split('\n\n')[-1].replace('that singer," she says, and she does not even blink.','your grandfather," she says.')};assert 'grandfather' in w['effects']['alt']['text']
    if s['id']=='ho_tl_cold': s['steps']['captain']['choices'][1]['win']['effects']['gear_add']=['A small whistle of walrus ivory, from Thorgils']
json.dump({"pack":"hearth4","version":1,"extra_topics":{"toste":topics},"scenes":S},open(R+"hearth4.json","w"),ensure_ascii=False,indent=1)
