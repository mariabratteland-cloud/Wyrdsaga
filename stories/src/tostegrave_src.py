import json
def o(t,n=None,**e): return {"text":t.strip(),"effects":e,"next":n}
def c(t,k,win,lose=None,roll=None,req=None): return {"t":t,"k":k,"req":req,"roll":({"stat":roll[0],"dc":roll[1]} if roll else None),"win":win,"lose":lose}
def b(i,n): return [{"id":i,"bond":n}]
P=lambda i,n,g,a,being,role,wish,flaw:{"id":i,"name":n,"gender":g,"age":a,"being":being,"role":role,"wish":wish,"flaw":flaw}
AK={}
toste=P("toste","Toste Fjallsmed","man","ancient","enigma","Wandering singer from the old Swedish lands in the east. Humble, dry and kind.","Finish one feast without running away.","He hides when he should speak.")
berg=P("bergny","Bergny","woman",57,"human","Your aunt. Short on patience and never wrong about soup.","Keep you alive and fed.","Says out loud what others only think.")
drifa=P("drifa","Drifa","woman",33,"human","Thrall and drummer. She jokes most when she is afraid.","Earn enough silver to buy her freedom.","Lies too fast.")
run=P("runolf","Runolf Greymane","man",51,"human","Leader of the jarl's men. Polite, tired and dangerous.","Bring his jarl an answer before the old man dies.","Obeys orders he knows are wrong.")
toste["aka"]=["stranger=A stranger","a man you have never met=A stranger"];berg["aka"]=["your aunt=Bergny","Your aunt=Bergny"];berg["pic"]="a7_3";drifa["pic"]="a6_2";run["aka"]=["The leader=The leader"];run["pic"]="a7_1"
S1={"id":"tb_empty_grave","title":"The Empty Grave","adult":False,"where":["hall","village"],"season":["spring"],"time":["night"],
"needs":{"flags":[],"not_flags":["tb_empty_grave_done","tb_end"],"state":[],"min_age":18},"cast":[toste,berg,drifa,run],"start":"feast","steps":{
"feast":{"text":"""The whole village has come to the spring feast in Alder Bay. The hall is hot and loud. Two pigs are roasting over the fire, and children chase each other between the tables.

You are trying to eat, but it is not easy. People stare at you, as they always do. They say you have the face of a god. The smith's son walks past with six bowls of soup, looks at you, and walks straight into a post. Soup flies everywhere. Your aunt Bergny hands him a cloth without even looking up. "Every single feast," she says.

Then you see a man you have never met. He is carrying a heavy bench into the hall, all alone, so that two old women can sit down. He has long, dark-blond hair with a few thin braids, a short beard, and a nose that was broken once.

He looks up and sees you. He smiles, turns red, takes a step back, and walks right into the beer barrel. The barrel tips over and starts to roll towards the fire.""","choices":[
c("Throw yourself in front of the barrel","do",o("""You jump over a bench and stop the barrel with your shoulder, one step from the fire. The hall cheers. The stranger comes running and helps you push it back up.

"Thank you," he says. "I have been here for a short while, and I have already tried to drown the fire in beer." His voice is soft, and he has trouble looking straight at you. Then a drum starts to beat. "Oh no," he says. "That is for me." He hurries away behind a curtain at the end of the hall.""","play",people=b("toste",8),xp=15),
o("""You jump in front of the barrel, but it is heavier than you thought. It knocks you down and rolls over your foot. The stranger throws himself after it and stops it with his back, so close to the fire that his cloak begins to smoke.

He pats out the smoke, limps over to you and helps you up. "That was my fault," he says. "The barrel is innocent." A drum starts to beat. He looks frightened. "I have to go. Please do not leave." He disappears behind a curtain at the end of the hall.""","play",hp=-2,people=b("toste",6)),("STR",12)),
c("Ask your aunt who the stranger is","talk",o("""Two farmers catch the barrel while Bergny looks the man up and down. "He came this morning," she says. "He carried water for the cook, chopped wood for the widow next door and fixed my gate. I asked what he wanted for it. He said he wanted soup."

She leans closer. "And here is the strange part. Old Oddveig nearly fainted when she saw him. She says he sang at her mother's wedding. Oddveig is seventy-nine." Before you can ask more, a drum starts to beat, and the stranger hurries behind a curtain at the end of the hall.""","play",people=b("bergny",5),flags=["tb_oddveig"])),
c("Look at what he drops when he stumbles","exp",o("""While the others chase the barrel, you see something shine on the floor. It is an old silver ring, the kind that is put on the finger of a dead man before he is buried. There is still dry earth in the pattern.

The stranger sees it in your hand and goes pale. "That is mine," he says quietly. "I was wearing it when I woke up in a place I did not like." He takes the ring with careful fingers. Then a drum beats, and he hurries behind a curtain at the end of the hall. You are left with dirt from a grave on your hand.""","play",xp=20,flags=["tb_ring"]),
o("""You see something shine on the floor and bend down for it. At the same moment the smith's son bends down too, looks at your face and forgets where he is. Your heads crash together.

When you can see clearly again, the stranger has picked the thing up and put it away. "Are you hurt?" he asks. He looks truly worried. Behind him a drum starts to beat. He bows quickly and hurries behind a curtain at the end of the hall.""","play",hp=-1),("PER",12))]},
"play":{"text":"""The drum beats faster. It is played by Drifa, a thrall who is saving silver to buy her freedom. "Good people!" she shouts. "Here is the man you all came to hear! Toste Fjallsmed!"

The stranger comes out from behind the curtain, dressed as a temple priest. His white robe is far too long, and he wears a mask with a huge, crooked nose. In one hand he holds a stick with a big wooden hand on the end. People start to laugh before he has said a word.

"Every sneeze is an insult to the gods!" he shouts. "Luckily for you, they have asked me to collect the fine."

He walks along the tables and points the wooden hand at one guest after another. An old man pays him with a fish. A child sneezes on purpose. Then the wooden hand stops right in front of your face, and the whole hall turns to look at you.""","choices":[
c("Sneeze, and demand your silver back","talk",o("""You sneeze as loudly as you can. Then you hold out your hand and say that you paid last year, and that the sneeze has clearly come back. You want your silver returned.

For a moment nobody moves. Then Toste laughs so hard that the mask slides down over his mouth. The whole hall laughs with him. Drifa beats the drum and shouts, "The priest has lost!" He takes the fish and gives it to you with a deep bow. When he stands up again, you can see his eyes through the holes in the mask. They look light brown in the firelight, and very happy.""","men",renown=3,people=b("toste",10)),
o("""You try to sneeze, but nothing comes. You stand there with your nose in the air while the whole hall waits. It takes a very long time. Someone in the back starts to clap slowly.

Then Toste sneezes for you. He falls to his knees in front of the wooden hand and begs it for mercy, and the hall roars with laughter. He has turned the joke away from you and onto himself. When he gets up, he whispers, "I have died on a stage much worse than that." You will remember those words later.""","men",renown=-1,people=b("toste",5)),("CHA",12)),
c("Take the stick and play along as the angry god","do",o("""You pull the stick out of his hand and climb up on the table. You make your voice deep and say that you are the god he has been stealing from. The hall screams with joy.

Toste throws himself flat on the floor. "Mighty one!" he cries. "I only took the silver to keep it safe from thieves!" You hit him softly on the head with the wooden hand. Even your aunt laughs, and she has not laughed since the winter. Nobody in the hall hears the horses outside.""","men",renown=4,people=b("toste",10)),
o("""You climb up on the table, but it is wet with beer. Your feet fly away from under you. Toste drops everything and catches you before you hit the floor, but the two of you roll into a pile of bread baskets.

The hall thinks it is part of the play and cheers. Toste has a loaf stuck on his mask's nose. "Are you hurt?" he whispers. "Say yes, and I will faint too, so that you are not alone." While people are still clapping, a dog outside starts to bark.""","men",hp=-1,people=b("toste",8)),("DEX",12)),
c("Say nothing and look towards the door","exp",o("""You do not answer, because you have heard something. Horses. Several of them, and close. Nobody rides to a feast this late in the rain.

Toste stops too. He looks at you, then at the door, and slowly lowers the wooden hand. All the fun has left his voice. "How many?" he whispers. You listen again. Three horses, and the sound of swords against shields. You tell him. "Then I have finished my last joke," he says. He does not run, because there are children between him and the back door.""","men",xp=15,flags=["tb_warned"],people=b("toste",5)))]},
"men":{"text":"""The door flies open and hits the wall. Wind and rain blow in, and half the lamps go out. Three armed men walk into the hall. The dogs crawl under the tables.

The leader is a big man with a grey beard. He takes off his helmet and bows politely to the oldest woman in the room. "Forgive me," he says. "My name is Runolf Greymane, and I serve Jarl Hergrim. I am looking for a singer called Toste Fjallsmed."

"What has he done?" your aunt asks.

"He died," says Runolf. "Eleven years ago. An axe hit him in the chest at my jarl's table. I carried the body myself. We buried him under a mound with his fiddle and a ring of silver. This spring a storm opened the mound, and there was nobody in it."

The hall is completely silent. Toste is still wearing the mask. Behind it he whispers, so that only you can hear, "Please say you have never met me.\"""","choices":[
c("Tell Runolf that the singer left yesterday","talk",o("""You stand up, and Runolf looks at your face and loses his words, as people always do. You use that. You tell him that the singer came through yesterday, stole a hen, and took the road to the north.

"A hen?" says Runolf. He almost believes you. Drifa nods so hard that her hair falls down. "My best hen," says your aunt, and wipes away a tear that is not there. Runolf sends one of his men out to look at the road. But he stays, and his eyes move slowly over the people in the hall. You have to get Toste out before he starts counting.""","escape",people=b("bergny",5),xp=20,flags=["tb_lied_well"]),
o("""You tell him that the singer took the road to the north. At the same time Drifa says that he went south, and your aunt says that he fell in the sea.

Runolf looks at the three of you and sighs. "I have children," he says. "I know what this is." He puts his helmet back on. "Close the doors. Every man in this hall will show me his chest. The one I am looking for has a scar from an axe." His men draw their swords, and a child begins to cry.""","trapped",renown=-1,people=b("runolf",-3)),("CHA",12)),
c("Ask what the jarl wants with a dead man","talk",o("""Runolf looks tired. "My jarl is old and sick," he says. "He will be dead before the summer is over. He does not want to punish the singer. He wants to know how he did it. He wants to get up from his grave too."

He says it as if he is ashamed. "And if the singer does not know?" you ask.

Runolf does not answer at once. "Then my jarl will cut him open and look for it," he says. Beside you, Toste has stopped breathing. Runolf turns to his men. "Close the doors. Look at every man's chest. We are searching for a scar from an axe.\"""","trapped",flags=["tb_knows_jarl"],xp=15)),
c("Let the roasting pigs fall on the floor","do",o("""You kick away the stick that holds the pigs over the fire. Both of them land on the floor in a storm of fat and sparks, and every dog in the hall wakes up at the same time.

It is madness. Dogs fight over the meat. A table falls over. The biggest of Runolf's men slips in the fat, slides across the whole floor and disappears under a bench. "The meat!" screams the cook. Nobody is looking at the priest with the crooked nose any more. You grab his sleeve and pull him towards the back door.""","escape",renown=2,flags=["tb_pigs"]),
o("""You kick at the stick that holds the pigs. It breaks, but the pigs fall the wrong way, and burning fat runs over the floor towards the children.

Toste moves at once. He tears off his long white robe and throws it over the flames, and stamps until the fire is dead. The children are safe. But now he stands in the middle of the hall in his own clothes, without the mask, and Runolf is staring at him. "By all the gods," says the old soldier. "You have not aged a day.\"""","trapped",hp=-1,flags=["tb_seen"],people=b("toste",5)),("INT",12))]},
"trapped":{"text":"""The doors are closed. Runolf's men stand in front of them with drawn swords. The guests press themselves against the walls.

Toste takes one step forward. You understand what he is about to do. He is going to give himself up, so that nobody else gets hurt. "It is all right," he says to you in a low voice. "I have been buried before. The worst part is the cold."

Runolf holds up a rope. He looks sad, but his hand does not shake. "I liked your songs," he tells Toste. "Come quietly, and I promise that nobody in this village will be touched."

Toste holds out his hands to be tied. You have only a moment before the rope closes around them.""","choices":[
c("Pull the rope out of Runolf's hands","do",o("""You grab the rope and pull with all your weight. Runolf is strong, but he did not expect it. He falls forward onto the table, and the bowls fly.

"Now!" shouts your aunt, and hits the nearest soldier on the helmet with an iron pan. It sounds like a bell. Suddenly the whole village is fighting. The smith's son throws soup, and this time he hits what he aims at. You take Toste by the arm and run with him through the kitchen, out into the rain.""","escape",moral={"courage":3},renown=3),
o("""You grab the rope, but Runolf pulls harder. You fall against the table, and the edge hits your ribs. One of the soldiers lifts his sword over you.

Toste steps between you. The sword cuts into his arm, and blood runs down his sleeve. He does not scream. He just looks at the young soldier and says, "You have hurt yourself too," and it is true: the boy has cut his own hand. In that second of surprise, your aunt opens the kitchen door and shouts, "Run, you fools!" So you run.""","escape",hp=-4,flags=["tb_toste_hurt"],moral={"courage":3}),("STR",12)),
c("Remind Runolf that a guest is safe at a feast","talk",o("""You speak the old law, loudly, so that everyone can hear. A person who has eaten in a hall is a guest until the sun comes up. Whoever hurts a guest loses his honour, and his children lose it too.

Runolf stands completely still. The old women at the wall start to nod. Slowly he puts the rope away. "Until the sun comes up," he says. "I will sit here and wait for it." He sits down on a bench and lays his sword over his knees. You have won one night. You take Toste out through the kitchen, into the rain.""","escape",moral={"honor":3},flags=["tb_guest_law"],people=b("runolf",8)),
o("""You try to speak the old law about guests, but you mix up the words. What you say is the law about lost sheep.

Runolf listens politely to the end. "I am sorry," he says. "He is not a sheep." Somebody laughs, high and frightened. But Drifa has used the time well. While all the men looked at you, she cut the ropes that hold the great curtain. It falls down over Runolf and his soldiers like a fishing net. You take Toste's hand and run through the kitchen, out into the rain.""","escape",renown=-1,people=b("drifa",8),flags=["tb_drifa_seen"]),("HIS",12)),
c("Let Toste decide for himself","adv",o("""You step back. Toste looks at you, and something in his face becomes softer. "Thank you," he says. "Most people try to save me without asking."

He lets Runolf tie his hands and walks calmly to the door. There he stops. "May I say goodbye to the cook?" Runolf nods. Toste goes into the kitchen, and you hear a crash. When you all run in, the window hatch is open, the rope lies on the floor, and the cook is laughing. Runolf runs out into the yard with his men. Your aunt pushes you towards the other door. "The woodshed," she whispers. "Hurry.\"""","escape",flags=["tb_own_choice"],people=b("toste",10)))]},
"escape":{"text":"""It is raining so hard that you can barely see your own feet. You and Toste hide in the woodshed behind the hall. Outside, Runolf's men run past with torches.

Toste sits down on a log and tries to catch his breath. He has lost one shoe. When he bends forward, his shirt opens a little, and you see it: a long white scar across his chest, right over the heart. Nobody lives after a wound like that.

He sees that you see it, and he closes his shirt. "You may ask," he says. "I do not have a good answer. I woke up in the dark with my fiddle in my arms, and I was very hungry."

A torch stops outside the door. A soldier says, "Did we look in there?" Toste looks at the back wall. One board is loose. There is room for one person at a time, and behind it lies the forest.""","choices":[
c("Push him out first and stay behind","do",o("""You push Toste through the hole and sit down on the log. The door opens. A young soldier lifts his torch, sees your face and forgets why he came. "I needed some peace," you tell him. "It is very loud in there."

"Yes," says the soldier. "Sorry." He closes the door carefully behind him. When you look out through the hole, the forest is dark and empty. But on the log beside you lies a small bird, carved from a piece of firewood. The wood is still warm from his hand.""",moral={"courage":2},flags=["tb_empty_grave_done","tb_stayed","tb_bird"],gear_add=["Small carved bird"],people=b("toste",12)),
o("""You push Toste through the hole and turn around, but the soldier has already opened the door. He sees Toste's shoe on the floor. He grabs your arm and drags you out into the rain.

Runolf looks at the shoe, and then at you. He does not shout. "Go home," he says. "I will not hurt you. But tomorrow I will search every house in this village, and people will be angry with you." That night you cannot sleep. In the morning a small carved bird stands outside your door. It has only one shoe.""",hp=-1,renown=-2,flags=["tb_empty_grave_done","tb_suspect","tb_bird"],gear_add=["Small carved bird"]),("CON",12)),
c("Go with him into the forest until dawn","adv",o("""You crawl out after him. All night you walk between the wet trees while the torches move behind you like angry stars. Toste limps in his one shoe and tells you a story about a goat, very quietly, so that you will not be afraid.

When the sky turns grey, you stop by a stream. "You must go home before your aunt comes looking for you," he says. "I am more afraid of her than of Runolf." You turn to say goodbye. When you look back, he has already gone. In the mud by the stream he has drawn a little bird with a stick.""",flags=["tb_empty_grave_done","tb_night_walk"],people=b("toste",12),hp=-1)),
c("Ask him if he is a dead man","talk",o("""He thinks about it. "I am cold, my foot hurts, and I would give my fiddle for a bowl of soup," he says. "I do not think the dead have such small problems."

You both nearly laugh out loud, and he has to bite his sleeve. The torch moves on. When it is quiet, he crawls to the hole in the wall. There he turns around. "Most people run when they see the scar," he says. "You asked if I was well. More or less." Then he is gone, and you hear him walk into a tree in the dark. "Sorry," he says to the tree.""",flags=["tb_empty_grave_done","tb_asked"],people=b("toste",15)))]}}}
S2={"id":"tb_nine_days","title":"Nine Days","adult":False,"where":["village","forest"],"season":["spring"],"time":["day"],
"needs":{"flags":["tb_empty_grave_done"],"not_flags":["tb_nine_days_done","tb_end"],"state":[],"min_age":18},"cast":[toste,berg,drifa,run],"start":"square","steps":{
"square":{"text":"""You wake up because somebody is hitting a shield outside. When you come out, the whole village is standing by the well.

Runolf's men have searched every house during the night. Doors hang open. Flour and blankets lie in the mud. In the middle of it all stands an old wooden chest with iron bands. It belongs to Toste. Beside it Drifa sits on the ground with her hands tied. There is a red mark on her cheek.

"This woman says she has never seen the singer," says Runolf. "But his chest was under her bed." He looks as if he has not slept. "At sunset I will burn the chest. And I will take her with me to the jarl, if nobody tells me where he is. Until then she can sit in the smithy."

Drifa looks up and sees you. "Good morning," she says. "I have had better ones." She is trying to smile, but her hands are shaking.""","choices":[
c("Tell Runolf to take off the ropes. She has done nothing","talk",o("""You walk straight through the crowd and stop in front of Runolf. You do not shout. You ask him if his jarl is so afraid of a drummer that he needs three armed men to tie her up.

Somebody laughs. Then more people do. Runolf's ears turn red. He bends down and cuts the ropes himself. "She stays in the village," he says. "If she runs, I take somebody else." Drifa rubs her wrists. When she walks past you, she whispers, "There is something in that chest that he must not find. Come to the smithy.\"""","plan",moral={"courage":2},people=b("drifa",12),flags=["tb_drifa_free"]),
o("""You tell him to let her go. One of the soldiers pushes you in the chest, and you fall backwards into the flour. You are white from head to foot. A small child asks if you are a ghost.

Runolf pulls his man away and helps you up. "Do not do that again," he says to him. Then he looks at you. "I do not like this work. Give me the singer, and it will be over." While he is busy with you, your aunt gives Drifa some water. Drifa whispers something in her ear.""","plan",hp=-1,people=b("runolf",3)),("CHA",12)),
c("Look closely at the chest","exp",o("""You pretend to clean up the flour and move closer. The lock on the chest has not been broken. But you see scratches around it. They have tried all night, and it will not open.

You also see tiny letters along the edge, so neat that they must have taken days to cut. They say: "If you can read this, you are standing too close." Under the text there is a little arrow. It points to the bottom of the chest. There is a second way in, and Runolf has not found it.""","plan",xp=20,flags=["tb_chest_secret"]),
o("""You bend down to look at the lock, and a soldier puts his boot on the lid, right in front of your nose. "Do you know this chest?" he asks loudly.

Everyone turns around. Runolf looks at you for a long time. "You sat close to him yesterday," he says slowly. Your aunt drops a whole basket of eggs on the ground. "Look what you made me do!" she screams at the soldier. She chases him around the well with a broom, and the question is forgotten. For now.""","plan",flags=["tb_suspect"],people=b("bergny",6)),("PER",12)),
c("Walk towards the forest to find Toste","adv",o("""You take a bucket, as if you are going for water, and walk past the last house. Nobody stops you. At the edge of the forest you find fresh wood shavings on the path. A bit further on there are more. They lead you between the trees, one little curl of wood at a time.

He knew that you would come. Or maybe he only hoped. You hear someone hum a sad tune, not far away.""","forest",flags=["tb_followed"]))]},
"plan":{"text":"""In the smithy it is dark and warm. Your aunt keeps watch at the door. Drifa talks fast and quietly.

"He asked me to look after the chest," she says. "I looked inside once. I know I should not have done it. There are masks and robes for his plays. But at the bottom lies a wooden doll with a jarl's ring around its neck. The ring has Hergrim's mark on it. Toste did not steal it. The jarl's own daughter gave it to him the night he died."

She swallows. "If Runolf finds that ring, the jarl will know that his daughter helped Toste out of the grave. He will kill her."

Outside, the sun is already on its way down. Two soldiers are stacking wood around the chest. One of them is yawning. In the forest behind the village you hear a fiddle play three soft notes, and then stop.""","choices":[
c("Creep up and take the ring out of the chest","do",o("""You wait until the soldier yawns with his eyes closed. Then you crawl under the cart, reach in below the chest and press on the boards. One of them slides to the side.

Your fingers find masks, cloth, something that feels like a wooden ear, and at last the doll. You pull it out and hide it under your clothes. Your heart beats so loudly that you are sure the whole village can hear it. When you are back in the smithy, Drifa starts to cry and hits you on the arm. "Never do that again," she says. "Well done.\"""","sunset",xp=25,flags=["tb_ring_safe"],gear_add=["Wooden doll with the jarl's ring"]),
o("""You crawl under the cart and find the loose board. But when you pull out the doll, the ring falls off and rolls across the ground. It stops against a boot.

It is the young soldier. He picks up the ring and sees the mark. He looks at you, and then at Runolf, who is standing with his back to you. Then he quietly gives you the ring. "She was kind to me when I was a stable boy," he whispers. "The jarl's daughter. Go." You run. Now one of Runolf's own men knows your secret.""","sunset",flags=["tb_ring_safe","tb_soldier_knows"],hp=-1,gear_add=["Wooden doll with the jarl's ring"]),("DEX",12)),
c("Follow the sound of the fiddle","do",o("""You climb out through the back of the smithy and run, bent low, between the houses. Behind the last fence the forest begins. The three notes come again, a little closer.

Wood shavings lie on the path like small white curls. Someone has been standing here for a long time, waiting and carving. Then you see him between the trees.""","forest")),
c("Think of a way to trick Runolf","exp",o("""You ask Drifa how heavy the chest is. Then you ask your aunt how well she can faint. She begins to smile.

When the soldiers change guard, your aunt faints loudly right in front of them. She falls like a tree. While both men try to lift her, the smith and his son turn the chest over, find a loose board and pull out the doll with the ring. Then they turn the chest back again.

Back in the smithy the smith puts the doll in your hands. "I would rather not be the one who owns this," he says. Only his son has left his lunch inside the chest. "I only hope they do not smell it," he whispers. "It was a very old fish.\"""","sunset",xp=25,flags=["tb_ring_safe","tb_old_fish"],renown=2),
o("""You think of a clever plan. You will carry a big basket of dried fish past the soldiers and drop it, so that they look the other way. But the basket breaks too early, and forty fish slide out over Runolf's boots.

He looks at the fish. He looks at you. "Why?" he asks. You have no good answer. But while everyone is laughing, your aunt gets her hand in under the chest and finds the doll with the ring. She hides it in her clothes and walks away as if nothing has happened. Runolf lets you go with a warning. He will watch you from now on. In the smithy your aunt puts the doll in your hands. "Keep it somewhere dry," she says. "It smells of fish already." ""","sunset",renown=-2,flags=["tb_ring_safe","tb_suspect"]),("INT",12))]},
"forest":{"text":"""Toste is standing behind an ash tree, with his fiddle in one hand and one bare foot. He is trying to look at the village and hide at the same time. He does not hear you.

"There you are," you say.

He turns around, sees you right in front of him, and panics. He spins to run and hits the tree so hard that a bird's nest falls down on his head. He stays on his feet, but only just. "I had planned to say something better," he says.

You tell him about Drifa, the chest and the fire. He stops smiling. "There is a ring in it," he says. "It belongs to the jarl's daughter. She dug me out of the ground with her own hands when she heard me knocking. She was thirteen years old. If her father finds out, it will cost her life." He gives you the bird's nest without thinking about it. "I will go down and give myself up.\"""","choices":[
c("Tell him that you have a better idea","talk",o("""You tell him that a dead hero is no use to anyone, and that Drifa would never forgive him. He opens his mouth, closes it again, and sits down on a stone.

"Then what do we do?" he asks. You see that nobody has said "we" to him for a long time. You make a plan together. He tells you about a loose board under the chest and shows you with his hands where to press. "And if you find a wooden ear in there," he says, "please be careful with it. It took me two weeks." You run back while the sun goes down.""","sunset",people=b("toste",12),flags=["tb_we","tb_chest_secret"]),
o("""You try to stop him, but you choose the wrong words. You tell him that he is only making things worse. He nods, as if he has thought the same thing many times.

"Yes," he says. "That is why I never stay." He starts to walk down towards the village. You have to run after him and hold him by the cloak. In the end he promises to wait until sunset, and not one moment longer. "Under the chest there is a loose board," he says. "If you want to save someone, save her.\"""","sunset",people=b("toste",-2),flags=["tb_chest_secret","tb_he_waits"]),("WIS",12)),
c("Ask how you wake up in a grave","talk",o("""He looks down at his bare foot. "Slowly," he says. "First you think that you have overslept. Then you try to sit up." He touches a small mark on his forehead.

"I do not know why it happens. I do not know if it will happen the next time either. That is what the jarl will not believe." He looks at you. "He thinks I am hiding a treasure. If I knew how to give somebody a second life, my brother would have had it." He tells you about a loose board under the chest. Then he goes quiet, and you run back to the village alone.""","sunset",people=b("toste",10),flags=["tb_brother","tb_chest_secret"])),
c("Give him your shoes, and hurry back","do",o("""You take off your shoes and give them to him. They are too small. He puts them on anyway and stands there with his heels outside, looking at them as if they were made of gold.

"Nobody has ever," he begins, and then he cannot finish. He clears his throat. "There is a loose board under the chest. Press on the left side." You run back barefoot over the cold ground. Behind you he plays the three soft notes again. This time he adds a fourth, and it sounds like hope.""","sunset",people=b("toste",15),flags=["tb_shoes","tb_chest_secret"],moral={"mercy":2}))]},
"sunset":{"text":"""The sun touches the sea. The whole village stands around the chest. Runolf holds a burning torch in his hand.

"Last chance," he says. "Where is Toste Fjallsmed?"

Nobody answers. The smith looks at his feet. Old Oddveig spits on the ground. Three years ago, half of these people would not even share salt with each other. Now they all stand together and lie for a man they have known for two days.

Runolf lowers the torch. The dry wood starts to burn. At that moment a rider comes down the hill at full speed. The horse is white with sweat. The rider falls more than he climbs down, and gives Runolf a piece of wood with runes on it.

Runolf reads it, and his face turns grey. "The jarl will not wait," he says. "He is coming here himself, with sixty men. He will be here in nine days.\"""","choices":[
c("Pull the chest out of the fire","do",o("""While everyone is looking at the rider, you grab the iron handle. It is burning hot. You pull anyway. The chest slides out of the flames and tips over, and masks roll out over the grass. Forty painted faces smile up at the evening sky.

Runolf could stop you. He does not. "Nine days," he says quietly, just to you. "If I were his friend, I would use them well." When you come home that night, a little pot of salve stands outside your door. Beside it lies a strip of birch bark with neat runes: "For the hand. I saw it from the tree. I am sorry. Thank you.\"""",hp=-2,moral={"courage":3},flags=["tb_nine_days_done","tb_chest_saved"],people=b("toste",15)),
o("""You grab the iron handle, but it burns your hand, and you have to let go. The fire takes the chest. One by one the masks turn black. From the forest you hear nothing at all, not one note.

Late that night you see him. He is on his knees in the ashes, searching with his fingers. He finds one single mask, the priest with the crooked nose. He sees you in the doorway and lifts it a little, as if to say that it could have been worse. Then he walks back into the dark. He has nine days.""",hp=-3,flags=["tb_nine_days_done","tb_chest_lost"],people=b("toste",8)),("CON",12)),
c("Ask Runolf whose side he is on","talk",o("""You walk up to him, so close that his men cannot hear. You speak as quietly as you can.

You ask him what his jarl means to do with Toste. "Cut him open," says Runolf, "and find out why he lived." You ask him if he is going to hold the knife. Runolf looks into the fire for a long time. "I carried him to that grave," he says at last. "I cried. He once sang my son to sleep when the boy had a fever." He throws the torch into the well. "I will search the forest tomorrow. I will begin at the wrong end." It is not a promise, but it is something. Behind you, two neighbours pull what is left of the chest out of the flames.""",people=b("runolf",12),flags=["tb_nine_days_done","tb_runolf_doubts"],xp=20)),
c("Call the village together for a secret meeting","talk",o("""You go from door to door in the dark. When midnight comes, the smithy is so full that people are sitting on each other. You tell them that sixty men are coming, and that you need their help.

It is quiet for a moment. Then the smith's son stands up, looks at you, and falls over a bucket. "I am in," he says from the floor. "Me too," says his father. One by one they put a hand on the anvil. In the dark outside the window hatch you hear someone who has been listening. He is blowing his nose.""",renown=4,flags=["tb_nine_days_done","tb_village_helps"],people=b("bergny",6)))]}}}
V={"feast":{"pic":"p2_1"},"play":{"pic":"p2_1"},"men":{"pic":"p2_1"},"trapped":{"pic":"p2_1","fx":"fire"},"escape":{"pic":"p1_3","fx":"rain"},"square":{"pic":"p1_2"},"plan":{"pic":"p3_3"},"forest":{"pic":"p5_1"},"sunset":{"pic":"p4_3","fx":"fire"}}
for S in(S1,S2):
    for k,v in S["steps"].items(): v.update(V[k])
# ---- after ChatGPT's report, part 8
E,F,N=S1["steps"]["escape"],S2["steps"]["square"],S2["steps"]
E["extra"]=[{"flag":"tb_guest_law","after":"run past with torches.","text":"Runolf himself has kept his seat. The old law says that they may not touch Toste before the sun comes up. It does not say that they may not follow him."}]
F["extra"]=[{"flag":"tb_guest_law","after":"Flour and blankets lie in the mud.","text":"Nobody has been hurt. Runolf kept his promise until the sun came up. But the old law says nothing about doors and flour."}]
for x in N["plan"]["choices"][2]["win"],N["plan"]["choices"][2]["lose"]: x["effects"]["gear_add"]=["Wooden doll with the jarl's ring"]
w=N["sunset"]["choices"][1]["win"]
assert "Cut him open" in w["text"]
w["effects"]["alt"]={"flag":"tb_knows_jarl","from":"Cut him open","text":"You ask him what he will do when his jarl orders him to cut a living man open. Runolf looks into the fire for a long time. "+w["text"].split("Runolf looks into the fire for a long time. ")[1]}
N["sunset"]["choices"].append(c("Press the loose board, and get the doll with the ring out before the fire takes it","do",o("""Everybody is looking at the rider. You drop to your knees beside the chest, reach in under it and press the loose board. It is already hot. Your fingers find cloth, and something that must be a wooden ear, and then a small round head. You pull out the doll and push it up under your tunic, just as the first flame comes through the lid.

Drifa sees the shape under your clothes. She closes her eyes, and breathes out for what must be the first time that day. The fire takes the rest: the masks, the robes, and the letters that somebody cut so neatly along the edge. But it does not get the ring, and nobody is going to kill the jarl's daughter for it.

That night there is something lying on your doorstep, on a strip of birch bark. It is a wooden ear, black along one side. "You saved the right thing," it says on the bark. "I found this one myself." """,None,flags=["tb_nine_days_done","tb_ring_safe","tb_chest_lost"],gear_add=["Wooden doll with the jarl's ring"],xp=25,people=b("toste",12)+b("drifa",10)),req={"flags":["tb_chest_secret"],"not_flags":["tb_ring_safe"]}))
d={"pack":"tostegrave","version":1,"scenes":[S1,S2]}
json.dump(d,open('/mnt/project-files/dnd-spill/design/scenes/tostegrave.json','w'),ensure_ascii=False,indent=1)
