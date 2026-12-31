# Guide to Wyrdsaga: stories

Wyrdsaga: stories is a Norse role-playing game for one player, with ready-written stories, real dice and no AI. The main game, Wyrdsaga, has an AI game master and lies in the folder above this one. The two do not share code or saves.

You read, check, or write drafts. Do not change any files here, and do not open pull requests, unless the owner asks you to in that very task.

## Where things are
- `read/files.txt` lists every text file. `read/hearth-scenes-*`, `read/hearth-people-*` and `read/admired-*` are the two big stories, which share one village, Alder Bay. The other files are smaller packs of scenes.
- `read/code-*` is the game code with line numbers. The same code is in `src/engine/`.
- The scenes themselves are in `src/*.json`. Every file in `read/` ends with `=== END OF FILE`. If you cannot see that line, you have not read the whole file.
- Always fetch the files again. Never check from memory.

## How the stories work
- The hero lives with aunt Bergny (57) on a small farm in Alder Bay. After every talk and every scene the player comes back to the menu: Talk with, Explore, See what is happening, Go to camp, Travel. The player likes this freedom, and short dialogues.
- One long rest is one night. 30 days are a month, 360 days a year. "Let time pass" jumps a week, a month, half a year, one year or five.
- `bond` goes from -50 to 100. `flags` remember what has happened. `facts` are secrets that open safe choices (💡). `needs` decides when a scene, a greeting or a topic can appear.
- Dice: 1 to 20 plus the ability. 20 always works, 1 never does, except with a cheat. DC 8 is easy, 12 normal, 15 hard.
- The gift of the hero's folk can be used once a day for a better roll. The player likes this way of doing traits.
- "+ extra choice" in `read/` is another way to answer, with its own words and the same result as the choice it names.

## Rules for every text
- Easy, natural English for somebody who reads English as a second language. Whole sentences, and nothing cryptic. The player must always understand what is happening and why.
- Something should happen in every step. Warm, funny and sometimes frightening. Do not make the stories milder.
- The Viking age, Norse myth and Nordic folk belief. No Christian ideas, and no things, food, words or customs from later ages. Later folk belief (nisse, hulder, nøkk) is allowed.
- Books do not exist here. People have rune stones, songs and tales.
- Every person must be the same everywhere: age, family, voice, wishes.
- Two people must not have the same first name.

## Love
- Everybody in romance is 18 or older, and nothing happens against anyone's will. The hero is 18 to 45 years old when the story begins, and can grow older and take part in later family stories. If you find any place where this can fail, put it first in the report.
- What happens at night is only mentioned, never described: "X and Y made love" or "X and Y spent the night together" (never "hooked up", which is not a word from that time). Never while a child is in the house.
- Only women can become pregnant, by a man. There is always a chance.
- How somebody asks fits who they are: a shy person is unsure, a bold one is not. A no may disappoint, but it never changes the bond.

## Toste Fjallsmed
- The owner's own character. A wandering singer who looks about 40 and is far older than that. No curse can touch him and he cannot die. Humble, dry, kind, young at heart, fond of graves and eerie things, with a crooked nose and a warm, slightly nasal voice. His jokes about his age vary.
- A hero who marries him does not grow older after the true love: a golden wind comes when the ring goes on. Never write that this hero grows old, unless the hero has said no to the gift (`ho_wind_declined`, in `ho_true_love`). Then they are still married, and the hero can change their mind later (topic `ts39`).
- His eyes are grey-green. In firelight they look light brown.

## Wanted, so do not report it

- Grown-ups in the village have lives of their own in the background (`lives.js`, texts in `read/lives-*`): they fall in love, spend a night together, marry, quarrel, part and have children. The hero only hears about it from the people themselves, or from a companion in the evening. Nobody gossips about a pregnancy: it is told, seen as a sign, or sensed by the hero's folk. The father can be the last one to understand it.
- Only the people who are there are shown above the text, and the one who speaks or acts is lit up (`seen.js`). Somebody who is only named, inside or outside quotes, is not shown. Where the rule cannot know it, `seen_src.py` and `seen_more.py` say who it is; `ta_pit` hides Toste until the hero finds out who he is.
- There is one Back button, always at the top left inside the game, and it stays in sight while the page scrolls (`side.js`, goBack). It closes what is open, or goes one step back, and it never leaves the journey: in the village it is dim. Whoever comes back to the game within twelve hours goes straight on where they were (`resume`).
- Twelve gods walk among people (`gods.js`, `gods_src.py`): now and then one of them is in Alder Bay for two days, on a road in the daytime and in the hall in the evening. A sign in the morning tells it, and the hero can call on one with an offering in the grove. The first time the god is "a stranger". Good friends meet in dreams. Gods may love, spend a night with or have children with grown people, but they do not marry. A night with a god takes a high bond, or a god who has taken an interest in the hero (`GD.woo`); how much it takes depends on the personality of the god. After some flirting the god asks, and the hero says yes, no or perhaps next time. A no may disappoint the god, but it never costs bond and never counts for an ending. Frigg and Eir only help, also at births.
- Eighteen beings live around Alder Bay (`beings.js`, `beings_src.py`, people in `crowd_e.py`): hulder, huldrekall, fossegrim, nokk, valkyrie, elves, jotnar, trolls, sea-woman, selkie, wolves, nisse, seeress and the family's own dís. An unknown one shows up about every fourth day, at most one in each place; friends (bond 15) are always there. The scene 'Look for those who are not quite human' calls one of them in the old way. Trolls and dark elves come out only after sunset. Fifteen of them can become lovers like the villagers; the nisse, the seeress and the dís are helpers during a pregnancy and at a birth. Wanted: those who change shape flirt, love and spend nights in human shape only.
- Reed Lake (place `lake`, an hour from the village) has an inn, a ferry, a temple above the ford and a players' cart. The people there come from "Finding Toste" (`crowd_f.py`) and work like the villagers. In that story they are guests; here they have lives of their own.
- Toste, Ylva, Rurik, Vigdis, Aslak, Alva and Yusuf can be flirted with and asked for the night from the talk menu, also by day, once their story has become romantic (Toste: when he is courting the hero). A hero who saved the first kiss can give it to Toste at any time.
- Odin (also as the guest Gest), Thor, Freyja, Loki, Freyr, Njord, Heimdall, Bragi, Skadi, Gefjon, Frigg, Eir, the huldrekall Rotfinn and the valkyrie Geirro got their own drawn sheets on 30 December. Odin's closed eye is his right one in every picture. The man of the sea, Brim (a draug) and the giants Uncle Berg and Tung have new sheets too. Sheets for Idunn, Sif, Baldr, Tyr and Hel are drawn and wait until they get a scene of their own.
- Children in all ages (`ages.js`, 30 December): six drawings (baby, child and teenager, girl and boy) get the hair the child has inherited, skin in between the two parents, and eyes and clothes of their own that never change. Baby until 3, child until 12, teenager until 18, then a grown face. Leif and Tora grow up in the same way. Tjorvi, Yrla, Eydun, Ragnfrid, Styr, Hogni, Eira, Arn and Asgerda have their own sheets from the same set. Wanted: children and teenagers never have a flirting face; that place on their sheets holds a cheeky one, and for babies a sleeping one.
- Children take after their folk (`ages.js`, `age_ears.webp`): a child of an elf, one of the hidden folk, a wolf-kin, somebody from the sea and so on gets the ears of the hero or of the other parent. Troll and dwarf children (3 to 11) have whole drawings of their own. Wanted: their teenagers use the human drawings, trolls with troll ears. Hallveig, Grjot and Urda have new faces.
- The three cats in Alder Bay (`cats.js`): Linulf is shy and needs two quiet moments, Bosi jumps on everything and adores Linulf, Smula watches over children. Each one calls now and then until it is a friend, and can then move in and give +2 for a day. They are never hurt, lost or in danger, and never part of the plot. That is wanted.
- What the hero does adds up (`deeds_src.py`, `deeds.js`, started 30 December): a choice can have a mark from -2 to 2 and belong to people, word or home. The choice counts, never the dice, and the player never sees the number. The twelve tasks in the village can end badly (`ho_bad_q_...`) or in the best way (`ho_good_q_...`); some days later something comes of it (scenes `ho_d_...` in `hearth11.json`), and a bad end can be put right there, which takes the flag away. Greetings that only fit a good end wait until then. Wanted: a tempting choice has no warning on it, and it never stands last. The three endings come later.
- The big scenes (Drifa, Ylva, Rurik, Torgrim, Oddveig, the mound, the stone, Leif, the barrel, the wedding) also have marks and extra ways out. Sixteen of them are bad (`ho_bad_...`); each one comes back some days later as `ho_d_bad_...` and can be put right with the first answer. The second half (Vigdis, Aslak, Vemund, the secrets, the birches, low water, the leeks, the drum silver, the last meal, the vote) has fourteen more. In a step where every way out has the same mark, nothing is counted.
- Twenty-four people say how it is going (`needs.how` in `hearth12.json`: good, okay or bad): one of them every second day at most, never in the first week, and not at home unless they live there. The ending is good from an average of 0.7 and bad from -0.25.
- The three endings of A Hearth of Your Own (`endings_src.py`, `endings.js`, 30 December): `standing()` gives good, okay or bad from all the marks and the friendships, never the dice. The feast is on Winter Nights, from the second winter on, and after a sad or half-empty one there can be a better one next winter. On the way there are small signs (`OMEN`), nine scenes that only happen when it stands like that (`en_...`), and six that come of the feast (`ho_d_en_...`).
- The story of the hero and Toste has its own endings (`toste_ends_src.py`, `tends.js`, 30 December): sweetheart or friend, each good, okay or bad (`ho_tend_*`). `W.td` counts what is chosen in his story. The ending comes twelve days or more after his last scene; a better one can come later, never a worse one. In the bad one he goes away at dawn (`tosteMoves`), but never while a child of his is on the way or under two, and there is always a way back (`ho_tback_love`, `ho_tback_friend`). A cheat chooses the ending. Test: `tends.js`.
- The hunt for the man no curse can touch has three endings, too (`hunt_ends_src.py`, `hunt.js`, 30 December): it stands on its own, without a town, so `HT` counts what is chosen scene by scene. The sad ending needs at least three bad things that were never put right. Eight of them come back on the road (`th_d_*`), most of them on the way home, and can be put right there. After the sad ending comes `en_th_ice`, where the hero meets Toste again. Test: `hunt.js`.
- The short stories end with a last page, "How it went afterwards" (`small_ends_src.py`, `smallEnd()` in `hunt.js`, 30 December): good, okay or sad, from all the choices of the story and never from one alone. Whoever walks away at once hears nothing more. All 48 short stories have them, the love stories too (31 December): a no, a friendship or a goodbye is never weighed (`NO` in `small_ends_src.py`), and a couple who part hear no page about the couple. Test: `smallends.js`.
- Everybody has a drawn face (30 December): people who only appear in one scene or one small story get their sheet from `faces_src.json` (story, person, sheet), which sets `fk` on them. Small stories that never meet may share a face, but two people in the same scene never do. The old photo-like faces are not used for people any more.
- Letting time pass (`time.js`, `meanwhile.js`, 30 December): the days go by one at a time. When something happens the player lives it, and then the clock goes on by itself until one summary at the end, also of the nights nobody mentions: couples and lovers who have said yes share a bed about twice a week, and each night can lead to a child. Wanted: more small everyday scenes in `meanwhile.js`.
- Ten beings and five extra people were drawn whole on 29 December (Lindvara, Strykvid, Tjernulv, the nisse, Aunt Gyda, Lysander, the man of the sea, Grandmother of the hidden folk, the mara, and Skarde, Runa, Alvild, Dagny, Kettil). More gods and beings are being drawn; until then some of them wear mixed or older pictures.
- Asgerd or Askel, Birka or Birkar, Eldbjorg or Eldar, Vigrun or Vigmar, Mildrid or Mildar, Ravnhild or Ravnkel (`crowd_g.py`, ids ending in `_w` and `_m`): only one of each pair lives in Alder Bay in a journey (`meant()` in `crowd.js`), so that the two have the same words is wanted. Mildrid and Mildar are 18, grown up, with a house of their own.
- Aunt Bergny, the children and Toste are never part of this. Ylva, Rurik, Vigdis, Aslak, Alva and Yusuf only find a steady partner when the hero has chosen somebody else, or after a year. Somebody who has a partner says no to the hero, unless the cheat Freyja's allure is on. Toste has lived for ages, most likely alone, and nobody has ever been as dear to him as the hero. Never write him as somebody who falls in love easily, and never give him a sweetheart, a wedding or a child with anybody but the hero.
- Cheats override the normal rules and make the game easier. Never suggest weakening them. Only the age and consent rule stands above a cheat.
- The village has more love and more jokes than a real one would have.
- The story saves itself after every long rest. Every journey (`W.jid`) has its own folder with the hero's picture; a folder shows the five newest saves, the newest first, and the rest under "Older saves". Saves the player made are never removed automatically.
- A day has a morning (`W.part` 0), an afternoon (1), an evening (2) and a night (2 with `W.late` 1). Time only moves when the player waits at the camp, has a party or rests. What needs the evening also works at night. Children sleep at night. A party always ends with a long rest.
- A save made in the middle of a scene is from just before the scene. A scene counts when it is finished: the button Leave (then called "Undo and leave") puts everything back to how it was before it.
- Things that happen to the hero (news about a child, a big day for a child, a partner who has heard something) have no Leave button. `W.ev` in a save means that one of them is still waiting for an answer, and it comes back after loading.
- `ho_lover_<id>` is a love that is alive, `ho_night_<id>` is a memory. While `ta_m_friendnow`, `ta_undecided`, `ta_goodbye` or `ta_spring` is set, Toste is nobody's lover (`apart()` in the template). `ta_lovers` makes them sweethearts again.
- When time passes, two who have not spent a night together yet "wait with nights together" until the player chooses something else, and no child can come.
- A child who is fostered at twelve is away for a year (`k.back`) and comes home in a scene of its own.
- If Ubbe has married Alva, their son Thorir is the one who grows up and asks the hero and Toste to be grandparents.
- When the hero first says no to the golden wind and changes their mind later, they stop growing older on that day (`W.windDay`).
- Some packs (folktales, everyday, love, manylovers, firstmeetings, tostehunt, tostegrave) are single scenes without the village menu for now, and `tostegrave` is not finished.
- Nobody dies of old age yet.
- The game itself counts how old people are and changes ages that are named in a text (Oddveig, Njal, Bergny, Yusuf).
- Texts with a cradle or `{child…}` disappear by themselves when the first child is two years old. Pregnancy and the time of a birth come from `preg.js`. The first child with the husband or wife uses the scene `ho_child`; the ordinary menu opens it only for a foster child after `ho_winter`. Other births have a naming scene in `preg.js`.
- Toste and the cradle: the scene `ho_toste_wish` comes after the wedding. When the hero carries his child before that scene, `tosteCradle` in `pregfolk.js` comes instead, a few days after he has been told: not married (he had thought that he would be married first, but he is glad anyway), engaged, or married. The flag `ho_cradle` keeps it from coming twice. Test: `tests/cradle.js`.
- In every invitation at the hero's home, the game first says that all the children are sleeping at Oddveig's or Grelod's. The buttons always say "Say yes to a night together" or "Say yes, and make love", and "Say no, not tonight".
- Saying no never changes a bond.
- `extra` adds a sentence when something has happened, and `after` says where it goes in. `alt` replaces the text. `away` sends the household to Oddveig first. `gear_drop` takes a thing out of the bag.
- `extra` can also have `not` (shown only when that flag is not set) and `first` (goes before the text). A choice can ask for `not_flags`. `effects.alt` gives a result another text when its flag is set.
- The packs folktales, everyday, firstmeetings, love, manylovers and tostehunt are corrected in `src/packs_fix.py`, `src/love_fix.py` and `src/hunt_fix.py`. A choice that makes two people lovers must say so before it is taken.
- In the single scenes, `state` and `not_flags` are notes for the day the scenes move into the village. Until then the owner can open any scene from the list, to try it. If `min_age` is higher than the hero's age, the story begins by saying how old the hero is there. A scene for a father or a mother is only open to a hero who fits. `ask_married` means married to the net maker (id `netmaker`).
- When a love ends, `drop` takes away its flag (`ask_lovers`, `birk_lovers` and so on). A wedding that was put off (`ask_put_off`) comes back in `six_at_the_table`.
- "but with: …" on an extra choice means that its own effects are used in place of the ones it borrows.
- "its own effects" on an extra choice means that only the next step is borrowed.
- If the hero asks Toste to keep away from the farm (`ta_keep_away`), he does not come there, and he asks his question by the well instead (`ta_ask`). Only the hero can open the gate again.
- After the cuckoo in spring the two may be sweethearts (`ta_lovers`), friends (`ta_m_friendnow`) or not decided (`ta_undecided`). When they are friends or not decided, nothing romantic comes up. The hero decides later by talking to Toste (ts42 to ts44).
- At the wedding the kiss can wait (`ta_kiss_waits`). They still marry, the golden wind still comes, and the hero chooses the moment later (ts41).
- A choice that leads to a night together says so in its label. A no never changes the bond.
- The boy in "There Are No Peas Left" and "The Little Boats" is Tjorvi, not Leif, because Leif may not have been met yet.
- Alva's offer is lost when the seven days are over. That is meant to be strict.
- Bergny hides far too many hams. That is the joke.
- Thorgils (49) is new in the village.
- Mittens and socks are made with one bone needle (nålebinding). Never write "knit".
- The hero's own pregnancy (or becoming a father) has its own texts for each of the 15 folk (read/pregnancy-1.txt): signs, dreams, a kick, the belly, the birth and the first days. A text marked nowinter, first or flag is only used when it fits. The birth of the first child with a husband or wife is the big scene ho_child instead.

## When you check
Read each file from the first line to the last. Look for:
1. people under 18 in romance, or something against somebody's will
2. scenes that can never open, flags that are needed but never set, choices that lead nowhere, lost saves, crashes
3. people, families, ages and events that do not agree between scenes, talks and greetings
4. somebody who knows a thing that has not happened yet, or talks as if a choice was another one
5. words and things that do not fit the age or the lore (name your source)
6. English that is wrong, cryptic or hard to understand
7. dull places where nothing happens, and choices that all feel the same

Then try to prove each finding wrong before you keep it. Mark doubts as "unsure". Say exactly which files you read to the end, and never write that no errors were found in something you have not read.

## The report
First to the owner, in simple Norwegian, five lines at most. Then ONE code block in English that can be copied to Claude:

```
WYRDSAGA STORIES REPORT
Date:
Files read to the end:
Files not read, or only partly:
FIX NOW (crash, lost save, stuck story, or the age and consent rule can fail)
LATER (everything else, most important first)
```

For each finding: number, file, scene id and step, a short exact quote, what is wrong, how the player notices it, how sure you are, and the exact new text you suggest. Write "none" under an empty heading.

## When you write new scenes
Use the same JSON format as `src/hearth3.json`. Take ids that are not in use, set every flag that a later scene needs, give each step at least three choices that differ in nature, and give both outcomes of a roll something interesting. Send the file as `.json`.
- Hair colour: the hero's hair can be chosen (as painted, or ten colours). Children of the hero's own blood inherit it as in real life (hair.js): red is hidden and must come from both parents, three genes make hair darker, grey and white are never inherited, and fair children often get darker around the age of eight. So never write a fixed hair colour for the hero or the hero's children.
