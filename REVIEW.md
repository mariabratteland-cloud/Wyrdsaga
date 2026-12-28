# The big review of Wyrdsaga

You are a very careful reviewer. Wyrdsaga is a solo Norse role-playing game with an AI game master. You will be told which part to do: N, A, B, C or D. Do only that part, but do all of it. There is plenty of time and quota, so depth matters more than speed.

Do not change any files. Do not open a pull request. Work on the newest main.

Almost everything is in index.html. The rules sent to the AI game master are in `buildPrompt` and in the constants and functions whose names end in RULE or Rule.

## How to work, in every part
1. First make a list of every single entry in your part, taken from the code with a script, so nothing is forgotten. Count them.
2. Go through the list one by one. Read the whole entry and every place in the code that uses it. Never take samples. Mark each one as "ok" or with a finding.
3. Then do a second round with fresh eyes: go through the whole list again and look for what you missed, especially clashes between two entries.
4. Then try to prove each finding wrong. Read the code around it once more, and look for another place that already handles it. Keep only what survives. Mark the rest of your doubts as "unsure".
5. If you run out of room, say exactly where you stopped, so the next task can go on from there. Never say that a part is complete if it is not.

## Part N: only what is new
This is the usual check. Look only at what changed after the last checked commit:

LAST CHECKED COMMIT: ca29f55

1. Fetch the newest main and run `git diff ca29f55 HEAD -- index.html openrouter-shim.js` (use the commit written above). Make your list from that diff: every new or changed rule, entry, function and text.
2. For each one, read all the code and every rule it touches, also the old ones. Look for everything named in parts A, B, C and D: crashes, lost data, wrong numbers, rules that clash, old saves without the new fields, texts that do not fit the Viking age, and unclear English.
3. Test with small scripts where you can. If a browser is available, open the changed screens at 390x844 and 840x900 in dark and light mode, and say if anything is cut off, overlaps, or puts buttons on the right side.
4. If there is no difference, say so and stop. If you have room left after a finished part N, say so, but do not start another part by yourself.

If you cannot get the code or the diff, stop and say that first. Never write that no errors were found when you could not check.

## The nightly check
The nightly task reads the files for its weekday in `review/` (made from index.html at every update) and uses parts A, B, C and D as its checklist. Each finding is marked FIX NOW (the game crashes, a saga or data is lost, the game cannot go on, or the age and consent rule can fail) or MONDAY (everything else). The report says which files were read to the end. If the files could not be opened, that is the report.

## Part A: everything the player can choose
Traits, mega traits, what excludes what (`EXCL`), classes, backgrounds, starts, folk and folk gifts, blessings, charms, fears, calls, stories, tones and cheats.
For each: does the code or a rule really do what the text says? Does it fit the Viking age? Does it clash with another choice that can be made at the same time? Are the numbers sensible beside the others?

## Part B: lore and language
All lore cards, gods, beings, folklore, events, names, places, foes, gear and people. For each:
- Is it right in Norse myth or Scandinavian folk belief? Check against what the Eddas, the sagas and folk belief collections say, and name the source when you report a mistake.
- Did it exist in the Viking age? Look for things, food, plants, words, money, clothes and customs that came later, and for Christian ideas used as if they were normal in the game world.
- Is the English correct, and easy to understand for someone who reads English as a second language?
- Does the lore card say the same as the rules sent to the game master?

## Part C: the game master's rules
Read every rule word by word, also the ones that are only sent sometimes. Compare every rule with every other rule that can be sent in the same turn. Look for:
- two rules that say opposite things, or a rule that makes another one impossible
- rules that are never sent, are sent at the wrong time, or are missing when they are needed
- answers the rules ask for that the code never reads, and fields the code reads that no rule explains
- rules that differ between the stories without a reason
- long rules that could be shorter without losing any content. Write the shorter text.

## Part D: the code
Read all the code. Look for crashes, wrong numbers and lost data. Follow these from start to end: starting a saga, one turn, battle, damage and death, XP and levels, romance and pregnancy, birth, time skips, party, leader, heirs, Undo, saving, save points, save codes, old saves with missing fields, and strange or broken answers from the game master.
Write small test scripts in a temporary folder and run them for everything you can. If a browser is available, also play some turns in the real game with a made-up game master, on 390x844 and 840x900. For each finding say if you proved it by running it or only by reading.

## My own choices: do not report these
- Toste Fjallsmed is my own character. He cannot die, and magic does not work on him.
- A story's own rule wins over the general rules.
- Cheats are meant to override the normal rules and make the game easier. Never suggest weakening them, limiting them to "ordinary" checks or removing them (Mawk, 27 December). Freyja's allure must work on flirting and courting: that is its whole point. Only the age and consent rule stands above a cheat. Cheats are never mentioned in the story.
- Later folk belief (nisse, hulder, nøkk, Lussi) is allowed beside the Viking age.
- The look of the game. It is in DESIGN.md.

Everyone in romance is 18 or older, and nothing happens against anyone's will. If you find any place where this can fail, put it first in the report.

## The report
Answer me in simple Norwegian: how many entries there were and how many you checked, what is not finished, and the three most important findings.

Then give me ONE code block that I can copy to Claude, in English, with:
- the part and the commit you read
- entries found, entries checked, and exactly what is left
- every finding, most serious first. For each: a short exact quote to search for in index.html, what is wrong, how the player notices it, how sure you are (proved by running, sure from reading, unsure), and the exact new text or code you suggest
- the names of all entries you marked as ok, in one compact list

## Settled on 25 December (do not report again)
- The saga is meant to be hard and passionate (THE SAGA HAS TEETH). Do not suggest milder drama, violence or villains.
- Nobody under 18 has any romance, kiss, betrothal or marriage. This is final; report only ways around it.
- A refusal always stands and costs no bond by itself, but the refused person may sulk, grow angry or become a rival by nature. That is wanted drama.
- The story text is shown while it is being written. Holding it back would make the game feel slow; the rules and the state checks do the protecting.
- Relationship reports about people whose age is unknown are held (S.held) until the game master sends the age.
- Saves are checked and filled in by `mendSave()` before they replace anything; a code older than the saga on the device becomes a saga of its own.
- A cut-off answer from the game master changes nothing: the turn is undone and the player tries again. An answer with the story but no data at all is still accepted on an ordinary turn (not on a long time skip).
- Heirs must be at least 14 and keep their own age.
- A held report (`S.held`) keeps the day it happened and the player's words from that day.
- Heirs without a known age are offered only when the relation is clearly adult (spouse, parent, aunt, uncle, grandparent); the player then sets an age of at least 18. For other kin the game asks the game master for the age.
- When an heir shares the fallen hero's first name, the fallen one becomes "<name> the Elder" in the love, pregnancy and family records.
- An age like "18 days" counts as 0 (known to be a child), not as unknown.
- The opening fate counts as the first one: the next random fate waits at least 10 turns (3 on a time skip).
- An answer that ends with `error` or has a damaged piece is asked for again by itself (up to 3 tries); `content_filter` stops at once with its own message (`app_filter`).
- Heroes under 18 in the creator: "Promised away" is locked, and backgrounds and beginnings about love are swapped or left out (`fitAge`, `LOVE_TXT`, `crAdult`). A new hero must be 14 to 500 years old.
- When two records turn out to be one person, a known age under 18 is always kept, and the travelling companion's sheet wins.
- A save, save point, save code or backup made while the game master is writing holds the last finished turn (`stable()`).
- Keepsakes: the same name with a clearly different origin is another keepsake; the same one told again in other words is still filtered when it is reported.
- Some classes have no trained skills of their own; an empty list is then correct.
- Only a clear yes in the player's own words makes the hero engaged (`proposalSaid`); anything unclear leaves the proposal open.
- `S.young` remembers when a young person's age was first known; they turn 18 only after enough story days.
- Data that was started but is broken undoes the turn. If it happens three times in a row, the story is kept without the changes, on purpose, so weak models cannot leave the player stuck.
- A short "yes" from the player counts as an engagement only when that person's proposal is open or was spoken of in the scene just before (`askedBy`); an answer that names the marriage counts by itself. The hero is recorded as the one proposing only when the player wrote it (`heroProposed`), but the other may answer an open proposal later.
- `act0`, `ask0` and `eventDay` are the game's own fields; they are removed from every fresh answer.
- A correction from adult to child always counts, and love and unborn pregnancy records with that person are removed. An unclear age never erases a known one.
- `pregnancy_untracked` waits in `S.held` until both ages are known; more than 30 days along counts one year back, so an 18-year-old is then left out on purpose. An unknown father may stay unknown.
- The game master cannot declare the hero dead; only failed death saves end the hero's life. There is no "dead" field.
- A being in the game's own UNPROVOKED ATTACK may start a mystery.
- Every list of choices goes through `finOpts`: age, and no battle moves while the hero is unconscious (`DYING_OPTS`). While dying, no battle rules are sent.
- `rollAttack` never starts inside a running fight and goes by `world.place`, not by talk of travelling. Everyday stories get no monster attacks unless the player set beings to high or always. The opening scene gets no extra folklore.
- Toste leans in and the hero answers; between two who already share kisses, a hand or a light kiss may come naturally. That is wanted.
- `giftNow`, `HULDER_YOUNG`, `ageFate` and the young part of `tosteText` hold the texts for heroes under 18.
- After the choice in "Promised away" only the short continuation is sent (`wedNow`, `heroWed`).
- "Royal lover" needs a hero of 18 or older (`klAge`). Under 18 the love traits use `YOUNG_TR` (`heroTraits()`, `crTraits()`); the saved hero keeps the adult text, which returns at 18.
- `canSkip()` stops every time skip while a battle menu is open or the hero is unconscious; the Time button is hidden then.
- A dead mother's pregnancy gets one turn in which a saved child may be reported, then the record is closed without a birth (`deadN`).
- `ageless()` (Idunn's youth and the like) works from 18: a younger person grows up to 18 as usual (`grown()`), then stops ageing. The 18-year rules are unchanged.
- `thorNow()` adds +2 Strength only during a fight or an attack. Outside named environments `rollFolk` uses only night and farm lore.
- Splitting a mega trait needs one free slot; otherwise nothing changes and a message is shown.
- Part A is closed (report 12). `LOVE_TXT` guards ready-made, generated and the player's own texts (`ownOk`) for heroes under 18; the wording may be extended, not removed.
- A background the player picked is kept when new ones arrive (`bgPick`); leaving the hero page stops the writing (`bgStop`).
- Someone the game master marks as plainly human or mortal gets no lore card (`loreTxt`), whatever their name or trade. "One-eyed" and "trickster" alone never point to a god.
- Family names use the genitive table `PAR_GEN` in the game's simple spelling. "-bur" for non-binary heroes is on purpose.
- `FOES`, `PLACES` and `GEAR` accept compound words written together, with a hyphen or with a space. Some starting items (tools, horses, staffs) have no picture yet; that is known.
- The story "First love" (Mawk's wish, 25 December) is for heroes of 18 or older; every possible sweetheart is 18 or older too. It builds on the everyday rules (`ordRel`) and is locked under 18 (`LOVE_STORY`).
- `loreFor()` decides who a person is: exact name, aliases, being, then role; kin and service ("son of Loki", "servant of Odin") never count. `loreKey()` lets the search take plain letters.
- `asYou()` reads the hero's own name as "you" in the player's texts; `LOVE_TXT.test` also covers "I" and "my" and curly apostrophes.
- `ageGift()` is the one place for the young wording of god and folk gifts.
- Part B is closed (report 13). Only checking claims against outside sources remains.
- Outside sources were checked on 25 December (evening). Freyr is Freyja's brother, not her twin; Frigg spins with distaff and spindle (no cloud-spinning in the Eddas, no spinning wheels); Skaði is kept awake by the gulls.
- `THE WAYS OF PEOPLE` in the prompt holds the customs (honour, wooing and kin, marriage and divorce, house and hall, guests, rank). It steers reactions only and never blocks the player's choice. Test: `ways_t.js`.
- `HEARTS`: same-sex love is a matter of shame and honour (ergi, níð), not of sin or law. That wording is on purpose.
- Difficulty (`DIFFS`, `S.diff`; Mawk's wish, 25 December): Easy, Normal, Hard. Normal is the game as it was and sends no extra rule. Easy and Hard change the pause and chance of sudden attacks, the quiet after a fight, wounds (`wound()`, hero and companions), the DC line and what a death save needs; `DIFF_RULE()` tells the game master. Love rolls keep their numbers. The player's choice survives Undo and is never named in the story. Test: `diff_t.js`.
- On Easy, `seeksDanger()` gives the normal chance of an attack when the player goes looking for a being, a foe or its lair; the fight itself stays easy.
- The story "The hidden trail" (Mawk's wish, 25 December): the hero seeks out gods and beings one after another. Open to every hero, no mega trait, danger settings stay normal. Toste may cross the road by chance under his own rules. Test: `trail_t.js`.
- Backgrounds: `GENDERBG` holds ready-made ones for men, women and non-binary heroes, `FALLBG` the ones that fit all; `drawReady()` shows five. A change of gender clears every written text (Mawk, 25 December). Test: `bggender_t.js`.
- New content (Mawk's wish, 25 December; test `newstuff_t.js`): FYLGJA (`FYLG`, `hero.fylgja`, `fylRule()`; `fylWarn` gives the better of two hidden perception dice before some attacks), FAMILY and SECRET (`KINS`, `SECRETS`, `pastRule()`, `S.secretOut`), GAMES (`gamesRule()`, `S.game`, the score line `#gameBar`), SWORN SIBLINGS (`swornRule()`, `S.sworn`; friendship, open to every age), six traits, six classes, and three beings: Landvettir, Night raven, Hafgufa (Kraken). The brook horse is the nøkk, not a being of its own. Long rules are only sent when they matter.
- Full review, 26 December: `SENSES` (15 kinds) and `GODSENSE` (14 gods) say what each blood notices on its own; `sensesRule()` sends only those present ("WHO NOTICES WHAT"). `YOUNG_FATE` and `youngRule()` give heroes under 18 friendship, dares and family events, never romance. Test `senses_t.js`.
- Pictures of 26 December: `ANIM`/`animId()`/`animalOf()` (animal companions and live animals; food and carvings are not animals), `GEAR` g5–g14 (tools, food, herbs, finds). A thing without a fitting icon stays empty on purpose. Test `animal_t.js`.
- Lore names match whole words only: "Boris" is no risi (giant), a "draught" is no draug, and a mare is a horse; the night spirit is written "mara".
- The three cats Linulf, Bósi and Smula (`CATS`, `rollCat()`, `catRule()`, `catApply()`, `S.cats`, `S.catboon`; Mawk's wish, 26 December): every story meets each cat once for certain; only a befriended cat comes back, and a friend can move in when `S.home` exists. They have no effect on the plot, are never hurt, and give the hero and companions advantage on some rolls for 6 moves. Test `cats_t.js`.
- `ageSafe()` (nightly report, 26 December): for a hero under 18 every choice about love is left out (`LOVE_OPT`, `BED_OPT`); for a grown hero `youngAim()` turns a love choice aimed at someone known to be under 18 into "Talk with X as a friend". People of unknown age may stand in a choice; the event itself still waits in `S.held`. `heroBx()` takes only 0, 1, 2 or 3. Test `rules12_t.js`.
- Mawk's wishes, 26 December: trolls may roar "I smell the blood of Midgard!" (the fairy-tale line about Christian blood, made to fit the age). Toste may carry in benches and instruments before a feast and only answer "Yes" when asked if he is with the players. His jokes vary; "I am old, you know" is gone on purpose.
- Pesta (`rollPesta()`, `pestaRule()`, `S.pesta`; Mawk's wish, 26 December): the plague-hag of 1349 is too late for the saga, so a völva may only glimpse her, unnamed, once in a saga, and coughs afterwards without being ill. The picture `img/pesta.jpg` (`e.pesta`, `.vision`) stands just before the lines that show her. No effect on the plot. Test `rules12_t.js`.
- Nightly report of 27 December (all 11 findings handled; test `rules13_t.js`): `S.young` counts whole years only; "about 18" to "about 21" is an unknown age, "about 40" counts; on a turn longer than 30 days only people who were 18 when it began may have love in it (`young0`); the chosen time of a skip is exact; a failed skip keeps its time and text; `roomFor()` never drops an open quest or lead for a finished one; a half name removes a thing only when it can be nothing else. An age correction of the hero clears the hero's own love records only, because children are often named after others.
- Report of 27 December (saturday), findings 1–4: Freyja's allure (a cheat Mawk wants) still makes charm and flirting succeed, but only for liking and trust; a no to a kiss, a night or a promise always stands. `CHECK LAST TURN` is only sent when both were known adults, free of charms, at the time it happened (`adultOf`, `hazy`, `young0`). Without a game master the player's words and chosen time stay.

Fixed 27 December (Tuesday report), do not report again:
- Love-charmer and Royal lover are locked for heroes under 18. The troll-wife event is a shared meal with a grown daughter, a no is fine, and only heroes of 18 or older get it.
- The cheat "Freyja's blessing" has its full effect for adults; a hero under 18 gets help with making friends instead. Cheats override the normal rules on purpose: do not suggest weakening them.
- A human who shares a cat's name stays in the game. Smula heals companions after their own report. An overdue cat (25 scenes) goes before folk belief and blood events. A cat the hero owns gives no "A CAT IS NEAR" rule.
- A hero of the class Völva counts as the seer in the Pesta vision.
- Names (Mawk's wish, 27 December; test `names_t.js`): `COOL` holds bold film-style Viking names, drawn about 70% of the time; the plain `NAMES` stay. Names from other lands or later ages (Raven, Ash, Lagertha as a parent) and film-style bynames are on purpose. `namesRule()` sends a few unused ones for new people each turn. No name may match a god, a being or a lore card.

Fixed 27 December (Wednesday report; test `saves2_t.js`), do not report again:
- `openGame()` runs `finOpts()` on restored options. `allSaves()` picks the newest copy that can be read. The backup file always holds the open saga. A new hero is saved before the first scene; `S.open0` keeps the opening until it is told, and "Begin the story" asks for it again.
- Freyja's cat-hair amulet is shown and sent as a friendship token while the hero is under 18 (`itemNow()`); the stored text is unchanged on purpose.

Fixed 27 December (Thursday report; test `people2_t.js`), do not report again:
- A companion who also stands among the people is merged with `mergeInto()` before the age checks (sheet and bond kept). `youngClean()` also clears unborn pregnancies, and `sameRefs()` moves `S.young`.
- "Erik (the smith)" is merged with Erik only through `sameMan()`: the same trade, a disguise, or a god or Toste. Damaged dice in a log entry are skipped.

Fixed 28 December (the Monday list: the rest of the Friday, Saturday, Tuesday, Wednesday and Thursday reports; test `monday_t.js`), do not report again:
- Promised away: `promised()` remembers the hero's own betrothed (`S.wedTo`), `isHeroName()` compares whole names, so other couples and "Leifur" never count. The betrothed never falls out of the people list.
- `fightManner()`: only heroes with little battle experience are "clumsy, frightened"; the disadvantage for untrained heroes stays. `addPanic()` keeps four fight moves.
- No new fate or folk event while a fight or a death struggle goes on. A sudden attack gives way to a fate event, except when Loki's trick is set to "always": cheats override on purpose.
- `seasonOk()`: midsummer in summer, Lussi before Yule, the nisse's porridge at Yule.
- A plain human named after a god has no god's senses and no lore card; names like "Son of Loki" neither. Toste is the only exception. Dice for companions who join in the same turn are left out.
- Creator: late backgrounds and beginnings never replace a choice, own words, or another gender, age or story. New ordinary heroes start at 20 at most (`computeStats()`); administrator mode is free on purpose, and old heroes are not lowered.
- On the start screen the menu hides difficulty, cheats and saving.
- "Thing" is the assembly only with a capital letter or in words like "the spring thing". A new place without a picture shows the plain banner; the same place keeps its picture on purpose.
- Whole code read again on 28 December: women's name lists no longer hold men's names (`FOLK_NAMES`); intimate scenes are only mentioned everywhere in the rules; the cheat "Valhalla's glory" stores the natural level first (`xpRaw`), so foes never grow from a cheat.
