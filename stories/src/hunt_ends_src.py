"""How the hunt for the man no curse can touch ends (idea J, part 8, 30.12). ChatGPT: slutt8_raw.json (three endings, eight things that come of a bad choice). Here: the answers to those eight, and "First Ice", the way back to Toste after the sad ending.
Runs after deeds_src (which reads the marks and the new choices) and adds to tostehunt.json. When they come: huntNext() in tester/hunt.js"""
import json
R='/mnt/project-files/dnd-spill/design/scenes/'
D=json.load(open(R+'slutt8_raw.json'));H=json.load(open(R+'tostehunt.json'));C={}
for s in H['scenes']:
    for c in s['cast']:C.setdefault(c['id'],c)
def ed(o,a,b):
    t=json.dumps(o,ensure_ascii=False);a,b=(json.dumps(x,ensure_ascii=False)[1:-1] for x in(a,b));assert t.count(a)==1,(t.count(a),a);n=json.loads(t.replace(a,b));o.clear();o.update(n)
# ---- what comes of it. The first answer puts it right. due = after which scene it can come
A={
'scales':('A Twist of Horsehair','th_end','hall',[
 ('Go out and tell them that you never looked under the bench','talk',1,'word','''There are five of them on the step, and they've brought the scales. "I never looked under the bench," you say. "I wanted to get down the mountain for nothing." You give them the silver that Asgerda pushed at you. It isn't their silver, but they take it.

A woman with a blister hands you a bit of string. "Then you can hold it while we weigh." You stand there until dark with the pans at arm's length. Everything that anybody wants weighed gets weighed. Somebody weighs a hen.

When your arms start to shake, Asgerda puts a bowl of stew in front of you. You get the ladle without a crack in it.''',{'log':'You told the travellers at the inn that you had never looked under the bench, and held their scales until dark.'}),
 ('Take the silver and go out through the kitchen','do',-1,'word','''The kitchen door sticks. You put your shoulder to it and fall out into the yard, right in front of five people who have gone round the back to get out of the wind. The silver rolls in all directions.

They help you pick it up. That's the worst of it. A woman wipes every piece on her skirt before she gives it to you. "You must be the one who said they were fair," she says. "It's a good thing that there are honest people."''',{'silver':3,'log':"You took the silver and left the inn by the kitchen door. Five people helped you pick it up."})]),
'tracks':('Under Every Bush','th_pool_done','forest',[
 ('Tell him who swept the path, and show him the right way','talk',1,'people','''You tell him. It doesn't take long, and that makes it worse. "So it was you I was worried about," he says. "Under all those bushes."

You walk with him to the fork yourself. There you lay the last of the branches down for the pony, who has been looking at them for days. The hunter counts out the coins that his brother owes for the gate, and then he puts them back in his purse.

"You'll get there before me, with those legs," he says. "Tell him that it doesn't squeak any more. He'll know what it means."''',{'log':'You told the hunter that it was you who swept the path, and walked with him to the fork.'}),
 ('Point to the path he has not tried yet','do',-1,'people','''You point. He thanks you, and ties the branches back on the pony. "I couldn't just leave them," he says. "Somebody had gone to such trouble."

The pony won't go. It stands in front of you with its ears back until he has pulled it past. A good while later you hear him in under the trees. He's calling, in a kind voice, to ask if anybody is hurt.''',{'log':'You sent the hunter down one more wrong path.'})]),
'strip':('Short and Dry','th_end','coast',[
 ('Scrub your end, and then go and take down his other boards','do',1,'word','''You scrub until there's no SHORT left, and your knuckles have the same colour as the wood. Then you walk up along the river with an axe. He has put up nine. At the last one a couple are standing and counting the bends on their fingers. You walk them to the pool yourself, and you don't take anything for it.

When you come back, Embla has turned the board over. FIDDLES, it says now. "People are allowed to find me," she says. She hums a little. "Mother would have said that they're allowed to find her, too. She just wouldn't have put a price on it."''',{'log':"You scrubbed Embla's bends off the board and took down the other eight."}),
 ('Say that he paid you fairly for it','talk',-1,'word','''"Three pieces," says Embla. She hums the few notes that she always hums before she says something true. "I'd have given you four to leave it alone."

She takes the board back and scrubs your end herself. Under her roof a man asks if it's dry here, and whether that costs extra. Somebody hands her a coin for the seat. She stands there and looks at it for a while before she drops it in her apron.''',{'log':'You told Embla that Bard had paid you fairly for her bends in the river.'})]),
'reading':('No Baskets','th_tongue_done','coast',[
 ('Spread out your cloak for the fish, and learn to make baskets','do',1,'people','''He drops the cod in your cloak. Then he drops eleven more in it, since you're standing there. When everybody has got their share, you sit down on the landing with a bundle of willow, beside a woman with four fingers who works faster than anybody with ten.

By evening there are six baskets on the rope. Five of them are hers. The sixth looks like a nest that something has left in a hurry. "That one can hang in front," says the fisher. "Then people will keep their distance."''',{'log':'You gave your cloak for the fish, and made one very ugly basket for the ferry.'}),
 ('Hold out your hood, and say that somebody ought to make new baskets','talk',-1,'home','''The cod goes into the hood, head first. "Somebody ought to," says the fisher, and the whole line nods. The woman with the skirt says that two of them were her mother's.

For the rest of the day something wet slaps you between the shoulder blades every time you take a step. When you stop for the night, you find that there are two in there.''',{'log':'You got your cod in your hood. Nobody made any new baskets.'})]),
'knees':('The Cushion','th_price_done','road',[
 ('Take the cushion, and kneel on it yourself','do',1,'people','''"WHAT ARE YOU DOING?" asks Hrolleif. Round the bend come nine people with bread and cheese in a cloth. They have walked half a day to see somebody kneel, so you kneel. You tell them how you held your hand just too low while a man was choking.

Nobody laughs. One of them takes off his cap. Then he gets down beside you. He was the one who shouted for the cushion.

Hrolleif walks up and down in front of you all for a good while. "YOU MAY GET UP," he says. And then, not nearly so loudly: "I never used to know when to say that."''',{'log':"You knelt on Hrolleif's cushion yourself, in front of nine people who had come to see him do it."}),
 ('Tell them that he is resting, and that you can do the voice','talk',-1,'people','''You do the voice. It's a very good voice. You do the knee, too, and the hand that's just out of reach, and they laugh until one of them has to hold on to a tree. Somebody gives you two pieces of silver.

When they've gone, the cushion is lying in the middle of the path. He has left without it. You can see in the wet earth how he went. There is one foot, and then there is the other one, dragged after it.''',{'silver':2,'log':"You did Hrolleif's voice and his bad knee for the people who had come to see him."})]),
'spring':('The Calf Who Takes the Fares','th_end','forest',[
 ('Pay the calf, and go and tell Bard that it ends today','talk',1,'word','''The calf wants your left sleeve. It gets it. Then you walk down to the landing, where Bard is sitting in Steinvor's place with his feet up, and you take hold of the ferry pole.

"We shook on spring," he says. "I shook on something that wasn't mine," you say. It takes a while. It takes the whole afternoon and quite a lot of the other sleeve.

But when the sun goes down, it's Steinvor who stands there with the pole. She counts the fares, and finds that they're wrong. "Spring," she says. "It's early this year."''',{'log':'You broke a bad bargain and got Steinvor her ferry back before the ice went.'}),
 ('Climb over the gate','do',-1,'word','''It's a very low gate. You get one leg over. When you put your foot down, you're standing on the same side as before. You try the other leg. The cattle have stopped chewing.

"That one can do this all day," says Rota to the calf. She sounds impressed.

In the end you take the long way round. It's dark when you come to the ferry, and Bard takes your silver. The smile, he tells you, is free.''',{'silver':-1,'log':"You tried to climb over Rota's gate, and paid Bard for the ferry in the end."})]),
'iron':('Six When I Get Back','th_end','forest',[
 ('Get in under the other end of the pole','do',1,'people','''"It's my mark on it," says Steinvor. "I know," you say. "I cut it." You put your shoulder under the other end. It weighs as much as somebody who doesn't want to come along.

You take all seven together. You carry a man who wants to go home, and a woman who has forgotten where that is, and something very small that doesn't say a word, but holds on to your ear. On the last one the pole gets so light that you both look up to see if it's still there.

"Huh," says Steinvor. She straightens up, all the way, and something in her back says crack. Then she sleeps for two days, on your cloak.''',{'log':'You carried the last seven crossings together with Steinvor. Her back is straight again.'}),
 ('Say that six is not so many','talk',-1,'people','''"No," says Steinvor. "It was forty." She goes down to the water, and the groove in the leaves grows a little longer behind her. You hear her say good evening to somebody who isn't there. She asks them to mind their feet.

Your cloak is lying over a root. She has folded it, and brushed the leaves off.''',{'log':'You told Steinvor that six crossings were not so many.'})]),
'seat':('Two Stools','th_end','hall',[
 ('Give the carter the seat, and carry his food to him','do',1,'word','''The carter sits down. He sits very straight. You fetch soup, and bread, and more soup, and every time you come past, Leik gets up on the bench and announces you. "The servant of the one who paid!"

By the third bowl the carter has begun to enjoy it. He sends back an onion.

"That was better than the trial," he says when he gets up. "I didn't see any of that. There was a post." He says that you can ride for nothing next time, too. But you'll have to walk up the hills.''',{'log':'You gave the carter the seat he had paid for, and served him three bowls of soup.'}),
 ('Sit down on top of both of them, and take a bow','do',-1,'word','''You climb up, spread out your arms, and stay up there for quite a while. The whole hall roars. Leik claps louder than anybody. The carter laughs, too. He holds on to the bottom stool so that you won't fall.

When you've come down, he asks if he can have it now. He has been on his feet since this morning, and he's still got the hill left.''',{'log':'You sat on both stools at once. The carter held on to the bottom one.'})]),
}
CAST={'scales':['asgerda','bard'],'tracks':[],'strip':['embla','bard'],'reading':[],'knees':['hrolleif'],'spring':['rota','bard','steinvor'],'iron':['steinvor'],'seat':['leik']};OUT=[]
K={'hall':('hall',False),'forest':('forest',True),'road':('road',True),'coast':('coast',True)}
for e in D['echoes']:
    a=e['after'][7:];title,due,where,ans=A[a];f='ho_bad_th_'+a;i='th_d_'+a;ch=[]
    for n,(t,k,mark,th,x,ef) in enumerate(ans):
        E={**ef,'flags':[i+'_done']}
        if n==0:E['drop']=[f]
        ch.append({'t':t,'k':k,'mark':mark,'th':th,'win':{'text':x,'effects':E}})
    OUT.append({'id':i,'title':title,'adult':False,'where':[where],'season':['any'],'time':['day'] if K[where][1] else ['night'],'needs':{'flags':[f,due],'not_flags':[i+'_done','en_th_done'],'state':[],'min_age':0},'cast':[C[c] for c in CAST[a]],'start':'a','steps':{'a':{'text':e['text'],'choices':ch}}})
S={s['id']:s for s in OUT}
ed(S['th_d_strip'],'Embla is washing a board in the well bucket.','Outside her shed at Reed Lake Embla is washing a board in a bucket.')
ed(S['th_d_scales'],'as you come into the hall','as you come into the inn on your way home')
ed(S['th_d_knees'],"There's a cushion in the grove. Hrolleif is sitting on it, turning","There's a cushion beside the path. Hrolleif is sitting on it with his feet in the river, turning")
ed(S['th_d_knees'],'He gets up quickly and holds','He gets up quickly, with wet feet, and holds')
# ---- the endings
def fl(f):return 'ho_'+f if f.startswith('good_') else f
LOVE='''At first light Toste lifts his pack. His sleeve catches in the buckle. You reach out to free it, and he holds still until you're done.

"I love you," he says. "I need to go away for a while. I can't sit down with you tonight and hear you tell me how it all began."

He walks up the road. Once, at the bend, he turns as if you've called him. Under the scraps you find what he has left you. It's the stick your grandmother wound the band around. He has carved the little boats along it, and a message for you on the handle. "Meet me here when the lake freezes. I'll bring what I can remember."'''
for s in D['scenes']:
    s['needs']={'flags':['th_end'],'not_flags':['en_th_done'],'state':[],'min_age':0}
    for x in('state','label','k','at','who','repeat'):s.pop(x,None)
    s['season']=['any'];s['time']=['day']
    for st in s['steps'].values():
        for c in st['choices']:
            c.pop('bad',None)
            if c.get('thread'):c['th']=c.pop('thread')
            else:c.pop('thread',None)
            c.pop('mark',None);c.pop('th',None)
            c['win']['effects']['flags']=[fl(f) for f in c['win']['effects'].get('flags',[]) if f not in('good_th','bad_th')]
    for a in(a for st in s['steps'].values() for a in st.get('alt',[])):
        if a['flag'].startswith('bad_'):a['flag']='ho_'+a['flag']
    if s['id']=='en_th_bad':
        L=s['steps']['dawn']['alt'];j=[a['flag'] for a in L].index('th_wedding')
        for f in('th_open_home','th_lovers','th_home'):L.insert(j+1,{'flag':f,'text':LOVE})
    OUT.append(s)
# ---- when the lake freezes
def c(t,k,x,nxt=None,**e):
    e.setdefault('flags',[]);w={'text':x,'effects':e}
    if nxt:w['next']=nxt
    return {'t':t,'k':k,'win':w}
HUS='''The lake freezes on a night without wind. In the morning the ice is black and perfectly clear. There's a row of small round holes along the shore, where somebody has been out to test it with a stick, every single day.

It's warm in Embla's shed. The scraps lie in rows on the long bench, with a fiddle peg on each of them so that they won't blow away. Toste gets up so fast that he knocks over the stool.

"I had thought of something to say," he says. "It was good. I've been practising it on Embla." He looks at you. "It's gone." He picks up the stool and puts it down again, a little closer to the next one.'''
OUT.append({'id':'en_th_ice','title':'First Ice','adult':False,'where':['coast'],'season':['winter'],'time':['day'],'needs':{'flags':['en_th_bad_done'],'not_flags':['en_th_ice_done'],'state':[],'min_age':0},'cast':[C['toste'],C['embla']],'start':'ice','steps':{
 'ice':{'text':'''The lake freezes on a night without wind. In the morning the ice is black and perfectly clear. There's a row of small round holes along the shore, where somebody has been out to test it with a stick, every single day.

It's warm in Embla's shed. The scraps lie in rows on the long bench, with a fiddle peg on each of them so that they won't blow away. Toste is sitting with his back to you, trying to get a thread through a needle.

"I said when it freezes," he says. "I've been here for nine days, to be on the safe side. It just wouldn't." He moves over. There's room for one more on the bench.''','alt':[{'flag':f,'text':HUS} for f in('th_wedding','th_home','th_lovers','th_open_home')],
  'choices':[
   c('Sit down, and let him tell it all the way through','talk','''He tells it. He gets the order wrong and has to go back for a boat that he had forgotten. You have eleven questions. You hold on to the edge of the bench. Embla looks at your knuckles, and hums.

When he has finished, it's quiet for a while. "You didn't ask me anything," says Toste.

"No," you say. "I noticed," he says. He takes the needle and tries again, and this time the thread goes through.''','gap',log='You let Toste tell the whole story of the day he met your grandmother without asking him one question.'),
   c('Tell him whom you have been to see since he left','talk','''You don't tell him that you've become somebody else. You tell him about one door at a time. There was one where they let you in, and one where they didn't, and one where you had to chop wood first.

Toste listens with his head on one side. "What sort of wood?" he asks. Birch, you say. It was wet. He nods for quite a long time.

"I heard about that one," he says. "It was told to me rather differently. You were taller."''','gap',log='You told Toste about the doors you had knocked on since he left.'),
   c('Give him back the stick with the little boats','do','''He turns it round in his hand. The wood is dark and smooth where you've held it, all the way down to the handle. One of the boats is nearly gone.

"You've worn her out," says Toste. He rubs his thumb over it. "I made that one too thin. I was in a hurry to get away before you woke up properly. I'm not very brave in the mornings."

He puts the stick on the bench, between the two of you, and lays the first scrap along it.''','gap',log="You gave Toste back the stick. You had worn one of the boats almost smooth.")]},
 'gap':{'text':'''Embla weaves. Toste remembers, and you hold. New grey wool goes in where the old wool is missing, so that anybody can see which is which. Three boats get their crews back. The man in the door gets a nose. It's too big, and he says that it's quite right.

There's only one hole left. It's between two boats, where your grandmother once said something to him. "I lay awake over that all autumn," says Toste. "It came to me when I dropped my supper."

"She was about so high. I had lost one of her oars, and she was furious. She came up to me with the end of a rope and said: 'You can be sorry tomorrow. Hold this.'"

He holds out the end of the thread to you.''','alt':[],
  'choices':[
   c('Hold it','do','''You hold it. It takes all day. When you stretch out your fingers, he winds, and when he sighs, you let out a little more. Outside the ice sings, a long, low note from one shore to the other, and all three of you look up at the same time.

"That's my lowest string," says Embla. "It's a little out of tune," says Toste.

By evening the band is whole. It has more grey in it than blue. You measure it with your arms, the way your grandmother taught you, and he has to take the other end.''',flags=['en_th_ice_done','th_mended'],log="The lake froze, and Toste came. Together you filled the holes in your grandmother's weaving."),
   c('Ask if he wants to walk with you when it is finished','talk','''"I'd like that," says Toste. He thinks about it, and winds the thread twice round your thumb by mistake. "I ought to tell you that I walk rather slowly when I'm happy. It has annoyed people."

The next morning you go out on the ice. It creaks, and it holds. He walks very slowly indeed. Behind you Embla stands in the door with the band round her neck. She shouts that it's cold with the door open, and that you can turn round and wave as many times as you like, as long as it's the last time.

You turn round four times.''',flags=['en_th_ice_done','th_mended'],log='When the weaving was finished, you and Toste walked out over the ice together, very slowly.'),
   c("Ask Embla to weave today's picture at the very end",'talk','''Embla has got just enough blue left. It turns into a bench with three people on it. One of them has a crooked nose, and one of them has a ball of wool on their head, although that never happened.

"It did, a bit," says Toste.

He looks at it for a long time. Then he puts his finger on the one in the middle. "That's you, holding," he says. "She has got that exactly right." He takes a peg off the bench and puts it down on the corner of the wool, so that it won't blow away.''',flags=['en_th_ice_done','th_mended'],log="Embla wove the day of the first ice into the end of your grandmother's band.")]}}})
H['scenes']+=OUT
json.dump(H,open(R+'tostehunt.json','w'),ensure_ascii=False,indent=1);print('the hunt:',len(OUT),'new scenes')
