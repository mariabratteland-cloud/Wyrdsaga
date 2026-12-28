"""True love (Mawk, 28 December 2026): the golden wind at the wedding with Toste. Run after admired_fix.py and hearth3_fix.py."""
import json
R='/mnt/project-files/dnd-spill/design/scenes/'
d=json.load(open(R+'tosteadmired.json'));s=next(s for s in d['scenes'] if s['id']=='ta_good_door');S=s['steps']
def c(t,k,text,next,**e): return {"t":t,"k":k,"req":None,"roll":None,"win":{"text":text,"effects":e,"next":next},"lose":None}
b=lambda n,i="toste":[{"id":i,"bond":n}]
no=S['door']['choices'][2]
S['door']['choices']=[
 c("Say yes, loudly enough for the people at the back","talk","""Your yes is so loud that a hen flies up from under the bench. Toste laughs, and his shoulders come down at last. "Yes," he says, too. He has to say it twice, because the first one gets stuck.

"You have all heard them," says Bergny to the guests. She has got something in her eye. "Now the rings, before he starts to sing." """.strip(),"ring",flags=["ta_wed"],people=b(12)),
 c("Take hold of his shaking hands, and say yes only to him","do","""You take both his hands and hold them until they are still. Then you say yes, so quietly that only he can hear it. "Yes," he whispers back, just as quietly.

"WHAT DID THEY SAY?" shouts Oddveig from the hearth. "They said yes," says Bergny. "Both of them. I read it on their lips. Now the rings, before I start to cry." """.strip(),"ring",flags=["ta_wed"],people=b(14)),no]
wind="""In that moment a wind comes in through the open door.

It is not cold. It is the middle of the autumn, and it smells of grass and honey. And there is something in it that glitters: thousands of small golden grains, like sun on frost. They drift through the whole room, slowly, over the heads of the guests, around the lamp and up through the smoke hole in the roof. It is quite quiet. Somebody has stopped in the middle of a sneeze.

"Oh," says Drifa.

"Frost in the sun," says Snari, who knows about weather. "It comes in from the sea. My father saw it once." "It means a good harvest," says Oddveig. A child is running around, trying to catch it with a spoon. Your aunt brushes gold off her sleeve, and there is nothing in her hand when she looks. "Well, that was nice of it," says Bergny. And everybody agrees that you have been lucky with the weather.

Only Toste does not say anything. He is still holding your hand. He is looking at the ring, and all the colour has left his face, and he is smiling."""
S['ring']={"text":"The rings, and the wind with the gold in it.","pic":"p1_1","parts":[
 {"text":"""Drifa comes forward with an old sword, and on the blade there are two rings of silver, as the custom is. Toste has made them himself. One of them is a little crooked. "That one is mine," he says. "It goes with the nose."

You push it onto his finger. Then he takes the other one. For once he does not make a joke. He puts the ring on your finger, slowly and carefully, as if there was somebody asleep whom he was afraid to wake.""","pic":"p1_1","day":True},
 {"text":wind,"pic":"p1_1","day":True,"fx":"glitter"}],
 "choices":[
 c("Kiss him, now that he is your husband","do","""You do not wait until somebody tells you to. You put your hand on his cheek, and Toste shuts his eyes, like a man who has come in from the cold.

It is your first kiss as a married couple. He tastes of honey cake. He must have stolen a piece before the guests came.""","swirl",flags=["ta_first_kiss"],romance="toste",people=b(8)),
 c("Ask him in a whisper if he saw it, too","talk","""\"Yes," he whispers. "I saw it." He looks as if he wants to say something more, something long. But there are forty people in the room, and all of them are leaning forward.

"KISS!" shouts Oddveig. "I am an old woman, I cannot stand here all day!" So the long thing has to wait. Toste bends down, and stops just in front of your mouth, to be sure that you want it, too. You do. It is your first kiss as a married couple.""","swirl",flags=["ta_first_kiss"],romance="toste",people=b(8)),
 c("Wait, and let him find the courage by himself","exp","""He looks at the ring. He looks at you. You can see that he is counting to three, and that he has to start again. "May I?" asks Toste. He has kissed you with his eyes the whole day, and still he asks. You nod.

It is your first kiss as a married couple. It is a little crooked, because of the nose. You would not have had it any other way.""","swirl",flags=["ta_first_kiss"],romance="toste",people=b(10)),
 c("Lean your forehead against his, and save the kiss until you are alone","talk","""You put your hands on both sides of his face, and lean your forehead against his. "The other one is ours," you whisper. "We shall have it when nobody is counting." Toste breathes out. "I would like that," he whispers back. "I did not know how to say it to forty people."

"Is that ALL?" shouts Oddveig. "That is all YOU are getting," says Bergny, and she sounds very proud. You stay like that, with your eyes shut, nose to crooked nose. It is quite quiet in there.""","swirl",flags=["ta_kiss_waits"],romance="toste",people=b(10))]}
S['swirl']={"text":"The wind comes back, and goes around the two of you.","pic":"p1_1","parts":[
 {"text":"""And then the wind comes back.

This time it does not go past. It goes around you, around the two of you and nobody else, around and around, until your hair is flying and his braids are flying, and the gold is so close and so bright that you can see it through your closed eyes. It goes right through you, from the ring and down to the soles of your feet, like the first mouthful of hot soup after a whole day in the snow.

Something in you that has been running since the day you were born, quietly, like water under ice, becomes still.""","pic":"p1_1","day":True,"fx":"swirl"},
 {"text":"""When you open your eyes, it is over. A last golden grain lands on the end of Toste's nose, and goes out.

The guests are clapping and stamping on the floor. "Twice on the same day!" says Snari. "Now it is going to be a dry winter, you will see." Bergny dries her eyes with the cloth from the bread. "Lovely weather," she says, and blows her nose. "Lovely weather for a wedding."

Drifa has lifted the stick above her drum. Out in the yard the tables are waiting, and in the middle of the floor stands Toste's heavy chest of masks, which has got to be carried in to its new home.""","pic":"p1_1","day":True}],
 "choices":[
 c("Carry his chest inside together, before you eat","do","""You take an end each. It is heavier than it looks. Toste walks backwards, because he does not want to take his eyes off you, and that is why he walks straight into the door frame.

At the first attempt to get it through the doorway, Snari has to move his bench again.""","chest",flags=["ho_glitter"],people=b(5)),
 c("Ask Drifa to lead the two of you out to the wedding feast","do","""Drifa brings the stick down so hard that the spoons jump. She walks backwards through the doorway, beating her drum, and the two of you follow her out into the yard, hand in hand.

Toste starts to sing along. He gets as far as the line about the happy pair, and then he has to stop, and wipe his eyes.""","players",flags=["ho_glitter"],people=b(5)+b(10,"drifa"))]}
S['swirl']['parts'][1]['text']=S['swirl']['parts'][1]['text'].replace("in the middle of the floor stands Toste's heavy chest of masks, which has got to be carried in to its new home","just outside the door stands Toste's heavy chest of masks, which has got to be carried in to its new home")
json.dump(d,open(R+'tosteadmired.json','w'),ensure_ascii=False,indent=1)
# Which Side Did You Sleep On? The two of them do not get old
h=json.load(open(R+'hearth3.json'));w=next(s for s in h['scenes'] if s['id']=='ho_two_cups')['steps']['wall'];a="when we were old, exactly"
assert w['text'].count(a)==1
w['alt']=[{"flag":"ho_true_love","text":w['text'].replace(a,"in a hundred years, exactly")}]
json.dump(h,open(R+'hearth3.json','w'),ensure_ascii=False,indent=1)
