"""Who is shown and who speaks, set by hand after reading (29.12). seen.js guesses the rest.
scene: [how the piece of text begins, who: the one who speaks first, '-' = nobody of them; id=Name for another name under the picture]"""
import json,re
A={
'ho_tl_song':['Good day the old woman|ragnfrid','After that he sang the song every|ragnfrid','Toste does not go in|toste','You tell her that some songs|ragnfrid','You have walked for six days you say|ragnfrid','She lets you take her arm|toste ragnfrid'],
'ho_tl_graves':['Behind the last grave you see a|hallbjorn=A_stranger','The man is called Hallbjorn|hallbjorn','I took it out of there|hallbjorn','He swallows I only want|hallbjorn','He puts his arm into the hole|hallbjorn','Somebody has taken hold of it|hallbjorn','You have given it back you say|hallbjorn','You pull until you see stars|hallbjorn','The man with the spade gives|hallbjorn=A_stranger','When he sees that it is only|hallbjorn=A_stranger','Even you get cold all the way|hallbjorn=A_stranger','In his hand he is holding something|hallbjorn=A_stranger','Is somebody ill|hallbjorn=A_stranger','A grey haired man comes slowly|hallbjorn=A_stranger'],
'ho_tl_cold':['You count out ten pieces|thorgils','He has given his voice away|toste','Everybody hold your noses|toste'],
'ho_tl_road':['He is lining up the firewood|toste','You wake up in the night because|toste','But who is going to be the troll|kettil'],
'ho_e_pit':['It is quite nice down here|toste'],
'ho_e_horse':['HIM she says|- kormak','She looks at the man on the barrel|- kormak'],
'ho_e_goats':['Up there somebody is walking|toste','It is the ugliest one we have|toste'],
'ho_e_race':['One is not allowed to be|- toste','It goes sideways the whole|toste','He does not answer He walks|toste','Somebody has to be on the shoe|- toste','You go quietly from man|- toste','You see the dog yawn|toste'],
'ho_e_show':['She has only come with bread|bergny','she asks Somebody could FALL|bergny','The roar that goes up can|bergny'],
}
exec(open('seen_more.py').read()) if __import__('os').path.exists('seen_more.py') else None
flat=lambda t:re.sub(r'\s+',' ',re.sub(r'[^a-z ]',' ',t.lower())).strip()
O={k:[['*' if a=='*' else flat(a),[y.replace('_',' ') for y in b.split()]]+([c] if c else []) for a,b,c in((x+'|').split('|')[:3] for x in v)] for k,v in A.items()}
json.dump(O,open('tester/seen.json','w'),separators=(',',':'))
