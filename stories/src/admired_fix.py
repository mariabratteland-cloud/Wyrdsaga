"""tosteadmired_old.json + rewritten scenes from ChatGPT (tosteadmired2_raw.json, later tosteadmired3_raw.json) -> tosteadmired.json. My corrections are kept here."""
import json,os
R='/mnt/project-files/dnd-spill/design/scenes/'
raw=open(R+'tosteadmired2_raw.json').read()
def sub(a,b):
    global raw
    a,b=(json.dumps(x,ensure_ascii=False)[1:-1] for x in(a,b))
    assert raw.count(a)==1,(raw.count(a),a); raw=raw.replace(a,b)
# the story can start at any time of the year
sub("At the spring feast in Alder Bay,","At the feast in Alder Bay tonight,")
sub("I was hoping to keep it till the spring.","I was hoping to keep it a little longer.")
sub("There's still enough light in the summer night to see","There's still enough light in the sky to see")
sub("with half an apple for you","with a piece of cheese for you")
sub("with a berry held between","with a hazelnut held between")
# Drifa may be free already
sub("Drifa is a thrall in the hall. He expects her to eat there while she waits","Drifa came to this hall as a thrall, a servant without freedom. He expects her to eat down there while she waits")
# plainer
sub("I hear you live with someone who could find us work till dark. I'd ask you for a shorter day but I've run out of bark.","I made this spoon to say hello. I walked up here before the lark. I had some more to say to you, but now I've got no room or bark.")
sub("At the kitchen door Bergny makes way","At the door Bergny makes way")
new={s['id']:s for s in json.loads(raw)['scenes']}
if os.path.exists(R+'tosteadmired3_raw.json'): new.update({s['id']:s for s in json.load(open(R+'tosteadmired3_raw.json'))['scenes']})
d=json.load(open(R+'tosteadmired_old.json'));d['scenes']=[new.get(s['id'],s) for s in d['scenes']]
S={s['id']:s['steps'] for s in d['scenes']}
st=S['ta_ladle']['pea'];st['alt']=[{'flag':'ho_drifa_free','text':st['text'].replace("bring her a good deal of the silver she needs to buy her freedom","bring her enough silver for a drum of her own")}]
assert st['alt'][0]['text']!=st['text']
for x in S['ta_embers'].values(): x['pic']='p4_3'
for i,ks in {'ta_sun':['table'],'ta_verse':['fire'],'ta_bride_chest':['model','goods','answer'],'ta_good_door':['door']}.items():
    for k in ks: S[i][k]['pic']='p1_1'
for i,ks in {'ta_hay':S['ta_hay'],'ta_sun':['road'],'ta_spoon':S['ta_spoon'],'ta_verse':['flowers','step','lamp'],'ta_bride_chest':['lane'],'ta_good_door':['chest','players','outside']}.items():
    for k in ks: S[i][k]['pic']='p1_2'
S['ta_two_packs']['farm']['pic']='p1_3';S['ta_sun']['pail']['pic']='p1_1'
for k in S['ta_missing_oar']: S['ta_missing_oar'][k]['pic']='p4_3'
S['ta_two_packs']['water']['pic']='p4_3';S['ta_two_packs']['hill']['pic']='p4_1'
S['ta_verse']['fire']['fx']='fire'
for k in('gate','road','knife','yard'): S['ta_cap'][k]['fx']='rain'
# the same faces as in the calm story, and a face for whoever is talking
PIC={'bergny':'a7_3','drifa':'a6_2','oddveig':'a7_2','grima':'a1_3','kormak':'a9_4','snari':'a2_3'}
AKA={'ta_first_bench':['stranger=A stranger','The man=The stranger'],'ta_ash_tree':['The man=The man with the fiddle','the man comes=The man with the fiddle'],'ta_bride_chest':['He','he','his','him','His'],'ta_cap':['He','he','his','him','His','a man stops=A man']}
for s in d['scenes']:
    for c in s['cast']:
        if c['id'] in PIC: c['pic']=PIC[c['id']]
        if c['id']=='toste' and s['id'] in AKA: c['aka']=[x if '=' in x else x+'=Toste Fjallsmed' for x in AKA[s['id']]]
json.dump(d,open(R+'tosteadmired.json','w'),ensure_ascii=False,indent=1)
print(len(new),'new scenes of',len(d['scenes']))
