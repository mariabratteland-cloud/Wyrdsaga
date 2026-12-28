"""hearth2_raw.json (from ChatGPT) -> hearth2.json: my corrections, kept here so that they can be made again."""
import json
R='/mnt/project-files/dnd-spill/design/scenes/'
h=json.load(open(R+'hearth2_raw.json'))
S={s['id']:s for s in h['scenes']}
S['ho_vemund']['title']='The Empty Seat'
S['ho_drum_silver']['needs']['not_flags'].append('ho_drifa_free')
for i in('ho_n_vigdis','ho_n_aslak'):
    for st in S[i]['steps'].values(): st['pic']='p1_1'
def q(t,a,e,x,y,log): return {"title":t,"start":a,"end":e,"steps":[[a,x],[e,y]],"log":log}
h['quests']=[
 q("A Blessing from Rannveig","ho_vigdis_love","ho_with_vigdis","You love Vigdis. Find out what her mother once did with her wedding cloak, and then talk to her in the village.","Rannveig has said yes.","Rannveig gave you and Vigdis her blessing."),
 q("A Blessing from Vemund","ho_aslak_love","ho_with_aslak","You love Aslak. Find out why his uncle lost his seat at the jarl's table, and then talk to him in the hall.","Vemund has said yes.","Vemund gave you and Aslak his blessing.")]
json.dump(h,open(R+'hearth2.json','w'),ensure_ascii=False,indent=1)
