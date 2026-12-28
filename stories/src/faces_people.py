"""Which face the twelve people of Alder Bay get for each piece of text, chosen by hand (28.12). Numbers = lines in faces_pieces/<id>.json (made by tests/pieces.js <id>).
python3 faces_people.py puts them into tester/faces.json beside Toste (run it again after faces_src.py). Pieces that are not listed keep the guess from the words, or calm."""
import json,re
D='/mnt/project-files/dnd-spill/design/scenes/'
M={
'ylva':dict(afraid='0 1 2 3 25 37 38 39 40',surprised='5 18 31 33 50 55 68 75',happy='10 17 19 24 27 28 30 32 42 43 49 56 58 70 74 77 78 81 87 91',flirty='7 20 21 48 65 85 86',angry='12 13 52',sad='14 34 35 51 53 59 88 89 90',shy='15 16 41 44 45 46 63 73 84',calm='4 6 8 9 11 22 23 26 29 36 47 54 57 60 61 62 64 66 67 69 71 72 82 83'),
'rurik':dict(afraid='1 2 3 11 14 16 25 74 75',shy='9 21 30 33 41 42 46 63 68 77',sad='10 15 17 20 28 32 52 54 67 69 70 71 95',angry='13 26 31 34',happy='18 19 22 37 45 56 62 78 79 80 91',surprised='24 44 51 61 81 90',flirty='47 60 64 66 82',calm='4 5 6 7 8 12 27 29 35 39 40 43 59 65 72 73 76 83 84 85 86 89 92 93 94'),
'vigdis':dict(happy='2 14 18 50 64 70 74 82 86 88 93 99 114',flirty='4 13 15 17 24 36 37 39 68 72 75 84 85 87 94 98 105 106 116',surprised='3 9 16 40 58 60 73 78 79 97 103',afraid='23 35 43 89 92 41',shy='12 31 51 52 61 63 91',sad='34 42 59 76 108 109 113',angry='26 55',calm='0 5 6 8 10 11 19 20 21 22 25 27 28 29 30 32 33 38 44 45 48 49 53 54 56 65 66 67 69 71 77 80 81 83 90 95 96 100 101 102 104 107 110 111 112'),
'aslak':dict(sad='2 6 7 9 10 11 19 81 84 86 87 88 89 90 93 105 106',happy='13 21 26 43 49 52 53 54 61 64 66 102',flirty='1 15 25 37 42 47 48 50 55 63 72 74 78',shy='16 17 20 28 29 38 80 94 101',surprised='33 70 73 75 76 92 95',afraid='46 58',calm='0 4 5 8 12 14 18 22 27 30 31 32 34 36 39 40 45 51 56 57 59 60 62 65 67 68 69 71 77 79 82 83 85 91 99 100 103 104 107 108 109 110'),
'bergny':dict(
 happy='4 6 13 17 40 42 43 44 46 49 67 89 96 108 119 136 159 169 178 184 186 199 208 209 212 214 215 220 221 229 235 242 243 252 260 303 304 307 308 318 336 337 371 387 414 435 438 451 452',
 flirty='15 34 48 77 78 79 92 98 114 120 134 164 174 194 222 223 230 236 274 283 286 296 297 298 302 310 313 316 320 323 348 349 357 360 373 388 390 425 431 439 445 449',
 angry='1 27 74 102 105 106 109 163 165 185 190 193 196 201 216 231 232 247 249 256 259 285 363',
 sad='8 23 24 25 36 71 81 82 84 86 87 101 116 117 122 123 128 141 153 158 162 166 167 171 175 188 195 213',
 afraid='3 50 121 124 137 149 154 168 329 331 332 333 334 335 339 341',
 surprised='5 7 9 29 62 63 151 160 170 192 202 217 218 219 237 250 253 277 292 312 372 376 379 384 397',
 shy='88 94 111 147 172 173 204 207 210 226 228 246 356 362 450 448',
 calm='0 10 11 12 14 16 18 19 20 21 22 26 28 31 32 33 35 39 45 51 56 57 60 61 64 65 66 76 80 83 85 90 91 93 95 97 99 100 103 104 107 110 112 113 115 118 125 126 127 129 130 131 132 133 135 138 139 140 142 143 144 145 146 148 150 152 155 156 157 161 176 177 179 180 183 187 189 191 197 198 200 203 211'),
'drifa':dict(flirty='2 4 28 41 45 63 87 118 121 122 125 127 134',sad='1 6 7 8 23 36 73 80 89',surprised='9 24 33 54 68 99 109 128',happy='18 19 20 21 27 42 44 55 60 64 98 105 110 113 129 130 133',angry='26 35 37 40 90 107',afraid='12 13 14 74 76 78',shy='10 11 57 58 119 120',calm='0 3 5 22 25 29 34 39 43 46 61 62 65 66 69 71 75 81 82 83 84 85 86 92 93 96 97 102 103 104 106 108 114 115 116 117 123 124 126 131 132 135'),
'oddveig':dict(angry='1 3 4 11 14 15 18 19 36 72 87',sad='2 5 8 9 20 63 105 174',happy='6 21 23 24 31 33 34 35 52 55 69 84 94 100 106 145 149 151 159 171 173 178 239',surprised='32 58 95 96 103 107 119 120 152 156 199',flirty='7 12 13 25 28 41 42 45 49 85 88 89 92 97 98 116 117 123 126 127 136 139 141 148 150 160 179 185 195 206 225 241',shy='10 27 39',calm='0 16 17 26 37 38 40 43 44 47 48 50 51 53 54 56 57 59 60 61 64 65 66 70 71 73 74 75 76 77 78 86 90 91 99 101 102 104 108 109 110 111 112 114 115 124 125 128 129 130 131 132 133 135 137 138 146 147 153 154 155 158'),
'njal':dict(afraid='7 53 56 73 80 81',surprised='6 9 33 58 59 69',angry='11 34',happy='13 22 29 30 65 68 75 76 83 94 95 97 100',sad='10 16 17 18 50 51 52 60 61 62 64 67 71 79 90 91',shy='20 21 57 63 72 77 92',flirty='28 35 36 38 45 47 48 66 70 86 89',calm='8 14 15 19 23 24 25 31 32 40 41 42 43 44 46 49 54 55 82 84 85 87 93 96 98 99'),
'alva':dict(surprised='0 1 2 24 25 64',flirty='16 23 28 30 33 36 44 46 50 55 56 59 61 73 32',happy='11 41 43 51 54 63 68 72',shy='22 26 40 70 74',sad='53 75',angry='21 27 31 71',calm='5 12 14 38 39 47 48 49 52 65 66 76'),
'yusuf':dict(flirty='6 20 27 34',surprised='7 13 43',happy='8 39 40 44 45',sad='9 32 37 41',angry='10 17',afraid='19 36',shy='26',calm='14 18 42'),
'grelod':dict(afraid='0 1 5 9 62',surprised='4 7 47 69',angry='24 44 45 48 50 56 63 70 77 94',flirty='16 17 27 28 29 32 33 34 36 43 65 88',happy='18 21 22 23 39 40 78',sad='30 53 54 89',shy='20 79 80 93 95',calm='2 12 14 15 19 25 26 31 35 37 38 41 42 46 51 64 67 90'),
'kormak':dict(happy='0 1 2 8 11 19 20 45 53 57 59 78',surprised='5 16 23 31 35 42 69',flirty='6 7 10 54 71 72 73',sad='12 13 14 21 22 24',shy='15 27 29 17 18',angry='33 37 38 43 44 62 64 70',calm='52 66 83 89 90 91')}
plain=lambda t:re.sub(' +',' ',re.sub('[^a-z ]','',re.sub(r'\s+',' ',t.lower().replace('-',' '))))
F=json.load(open(D+'tester/faces.json'))
for who,m in M.items():
    P=[x[2] for x in json.load(open(D+f'faces_pieces/{who}.json'))];N=[plain(x) for x in P];L=[];seen={}
    for g,ns in m.items():
        for n in map(int,ns.split()):
            assert n not in seen,(who,n,g,seen[n]);seen[n]=g;w=N[n].split()
            for k in range(5,len(w)+1):                       # as few words as needed to point at this piece alone
                s=' '.join(w[:k])
                if sum(s in x for x in N)==1:break
            else:s=' '.join(w)
            L.append([s,g])
    F[who]=L;print(who,len(L),{g:len(x.split()) for g,x in m.items()})
# texts that were changed or added after the pieces were made
for who,a,g in(('toste','There are seven of them. You can make out','flirty'),('toste','You can have it back on your birthday','sad'),('toste','It begins with two marks on a doorpost, and nobody','happy'),('toste','his shoulders. He is turning his ring around','calm'),('toste','Toste is quiet for a moment. Then he nods','calm'),('toste','"That I asked you? No." He pulls','happy'),('toste','Toste puts down what he has in his hands','surprised'),
 ('ylva','You point at the fog, but you think that it is','happy'),('rurik','"It was only a lamb," he whispers. "And I let','sad'),('rurik','"I had meant to ask you something before the well','shy'),('rurik','He nods slowly, as if somebody had given him something heavy','happy'),('rurik','"I am not asking," he says at once','shy'),
 ('bergny','Your aunt gives you a pleased smile','happy'),('oddveig','Oddveig is the oldest woman in Alder Bay, and','calm'),('grelod',"Grelod lays Rannveig's silver beside",'happy'),('toste','You give the whale its first hiccup with a','happy')):F[who].append([plain(a),g])
json.dump(F,open(D+'tester/faces.json','w'),ensure_ascii=False,separators=(',',':'))
