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
h=json.loads(raw);S={s['id']:s for s in h['scenes']}
for s in h['scenes']:
    for c in s['cast']:
        if c['id']=='runa': c['being']='human'
        if c['id']=='gest': c['being']='human';c['face']='odin';c.pop('pic',None)
for i,k in(('ho_guest_board','pot'),('ho_old_guest','table'),('ho_old_guest','ground'),('ho_two_cups','cups'),('ho_two_cups','wall')): S[i]['steps'][k]['pic']='p1_1'
S['ho_two_cups']['needs'].pop('yrs');S['ho_two_cups']['needs']['wed']=10
Q={q['start']:q for q in h['quests']}
Q['ho_moon_word']['moon']=1;Q['ho_alva_offer']['hold']['strict']=1
json.dump(h,open(R+'hearth3.json','w'),ensure_ascii=False,indent=1)
