"""Which face Toste gets for each piece of text, chosen by hand (28.12). Numbers = lines in pieces_toste.json. Run: python3 faces_src.py pieces_toste.json.
The result is tester/faces.json: {"toste": [["normalised words from the piece", "mood"], ...]}. Add new ones at the end of TALK or straight in faces.json."""
import json,re,sys
P=json.load(open(sys.argv[1]))
M={
'happy':'3 10 14 17 21 22 23 34 44 50 52 54 56 59 60 66 69 71 78 82 83 84 101 112 113 114 116 120 121 123 124 129 135 136 139 142 143 148 149 155 156 157 160 168 176 180 182 198 201 202 203 204 205 206 219 220 224 226 244 266 270 273 277 278 281 282 299 304 309 313 338 348 361 372 384 385 387 391 394 395 397 400 405 415 416 434 436 439 440 441 442 460 462 463 469 473 484 490 491 499 503 513 515 516 518 520 521 524 528 533 534 548 551 560 566 571 573 574 583 594 597 600 601',
'flirty':'12 13 49 86 92 166 175 221 225 229 274 345 346 349 350 352 362 389 419 420 443 493 511 576',
'shy':'1 2 5 7 9 16 24 25 26 27 32 33 81 125 131 137 140 141 174 181 185 195 200 208 210 248 259 284 286 287 296 302 307 343 351 355 356 363 364 365 366 367 368 369 370 371 377 378 379 427 431 445 476 485 497 509 510 522 536 559 570 582 596',
'sad':'38 45 46 47 79 87 88 89 90 104 110 134 158 169 170 171 179 196 231 237 239 241 288 289 290 291 293 305 306 308 314 374 375 380 381 393 396 424 425 428 430 466 470 471 504 505 519 531 564 565 568 572 584 585 586 589',
'afraid':'28 29 31 132 163 164 165 199 212 213 215 217 230 233 236 240 246 247 249 261 409 410 411 480 498 538 539 547',
'surprised':'36 58 62 63 95 98 99 103 105 106 122 152 161 209 228 271 283 323 333 376 421 435 451 464 553 563 575 592 598',
'angry':'126 127 454 465 467'}
TALK=[('he hits his thumb','shy'),('it looked as if it belonged by a fire','shy'),('forgets what he was saying','surprised'),('he quickly measures a hen','shy'),
('there is the married one','happy'),('trying to teach the goat to sit','happy'),('he laughs at himself','happy'),('a terrible song about a troll with no head','happy'),
('i loved everything that was dead or dangerous','happy'),('as if it was a great secret','flirty'),('laughing so hard that he has to hold on','happy'),('i have still had a good evening','happy'),
('he stops caught','shy'),('it knocks and drifa has got such a good beat','happy'),('there are seven of them a wave','flirty'),('you look so nice when you think','flirty'),
('toste listens with his mouth open','surprised'),('she always looks at me as if i had forgotten','sad'),('it is a very local wind','shy'),('he loses the thread in the middle','shy'),
('i pack my bag it has been easy','sad'),('i only got as far as the socks','shy'),('you will be cross because i have let the fire go out','happy'),('it feels good in the mouth','happy'),
('i have quarrelled with a goat and lost','happy'),('i have several boring stories','flirty'),('to be polite to old stones','happy'),('trying to eat it i had thought','happy'),('how good i am at being a bear','happy'),
('the way it does in an old scar before it rains','happy'),('it looks like a foot he does not say','shy'),('he is smiling while he tells it','happy'),('they say that nobody else sounds like me','happy'),
('that goat has never understood music','shy'),('my brother and i used to sing it in the boat','happy'),('i wonder where the others are','sad'),('but it had put the plate back','shy'),('you can have it back on your name day','sad'),
('but the chair is also very good','happy'),('you were very beautiful at the feast','happy'),('never before made him laugh','happy'),('one of the geese had bitten me','happy'),('i did not think of that until now','sad'),
('now i think i must show you this','happy'),('we will not have time for everything','happy')]
norm=lambda t:re.sub(r'[^a-z ]','',re.sub(r'\s+',' ',t.lower().replace('-',' '))).strip()
N=[re.sub(' +',' ',' | '.join(norm(x) for x in re.split(r'\{[^}]*\}',p[2]))) for p in P]
m={int(i):k for k,v in M.items() for i in v.split()}
out=[]
for i,p in enumerate(P):
    if p[0].startswith('th_') or not p[1]: continue
    t=N[i];w=t.split(' ');s=None
    for L in (6,8,11,16):
        for a in range(0,max(1,len(w)-L+1)):
            c=' '.join(w[a:a+L])
            if '|' not in c and len(c)>18 and sum(c in x for x in N)==1: s=c;break
        if s: break
    if not s: print('skipped, not unique:',i,p[2][:60]); continue
    out.append([s,m.get(i,'calm')])
out+= [list(x) for x in TALK]
json.dump({'toste':out},open('tester/faces.json','w'),separators=(',',':'))
print(len(out),{k:sum(x[1]==k for x in out) for k in list(M)+['calm']})
