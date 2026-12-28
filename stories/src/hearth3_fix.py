"""hearth3_raw.json (from ChatGPT) -> hearth3.json: my corrections, kept here so that they can be made again."""
import json
R='/mnt/project-files/dnd-spill/design/scenes/'
raw=open(R+'hearth3_raw.json').read()
def sub(a,b):
    global raw
    assert a in raw,a; raw=raw.replace(a,b)
sub("mistook the tax collector for","mistook the jarl's steward for")
sub("see the spring from the kitchen when","see the spring from the door when")
sub("alone in the house after supper","alone by the fire after supper")
sub("A one-eyed traveller asked me to take a message to Njal.","A one-eyed traveller sent you to Njal, and his sister got her seat back.")
sub("Alva has a chance to work in Reed Bay and wants someone she trusts beside her.","You stood beside Alva while she named her price.")
# ChatGPT's own check, report part 2 (28.12)
for a,b in[
 ("This is the bed on our first evening here together. That's you. That's me.",
  "This is the bed on the first night we slept in it together. That's you. That's me."),
 ('Dalla has agreed to pay Alva the same share of the takings as the cook in Reed Bay. Alva asks her to say it again in front of you and Yusuf so that somebody else will remember the bargain. Dalla says it very clearly. Then she goes to water her horses.',
  'Alva looks Dalla straight in the eye. "The same share as your cook in Reed Bay, and meals and a bed as well," she says. "Say it once more, so that Yusuf and my friend can remember it."\n\nDalla looks at Yusuf, and then at you. "The same share," she says very clearly. "That is the bargain." Then she goes to water her horses.'),
 ('He puts away his axe and takes the other end. Together you lift',
  'He takes the other end. Together you lift'),
 ('He reaches for the turf. "I\'d like',
  'He turns the piece of turf over in his hands. "I\'d like'),
 ]: sub(json.dumps(a,ensure_ascii=False)[1:-1],json.dumps(b,ensure_ascii=False)[1:-1])
h=json.loads(raw);S={s['id']:s for s in h['scenes']}
for s in h['scenes']:
    for c in s['cast']:
        if c['id']=='runa': c['being']='human'
        if c['id']=='gest': c['being']='human';c['face']='odin';c.pop('pic',None)
for i,k in(('ho_guest_board','pot'),('ho_old_guest','table'),('ho_old_guest','ground'),('ho_two_cups','cups'),('ho_two_cups','wall')): S[i]['steps'][k]['pic']='p1_1'
S['ho_moon_oar']['title']='The Seat He Kept for Runa'
S['ho_two_cups']['needs'].pop('yrs');S['ho_two_cups']['needs']['wed']=10
Q={q['start']:q for q in h['quests']}
Q['ho_moon_word']['moon']=1;Q['ho_alva_offer']['hold']['strict']=1
json.dump(h,open(R+'hearth3.json','w'),ensure_ascii=False,indent=1)
