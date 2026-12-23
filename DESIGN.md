# Wyrdsaga: design guide

A Viking Age text role-playing game, played on a folding phone. Warm, earthy, tidy and a little minimal.

## What you may change
- **Only `look.css`.** It loads after the styles in `index.html`, so its rules win.
- Never edit `index.html`, `demo.html`, `sw.js`, the scripts or the pictures in `img/`. They are generated, and edits there are lost.
- Work on a branch called `look` and open a pull request to `main`. Never push to `main`.
- If an idea needs new HTML, new text or a new picture, do not build it. Describe it in the pull request.

## See it
1. `python3 -m http.server 8000`
2. Open `http://localhost:8000/demo.html?screen=story&mode=dark`
   - screens: `start create story hero party quests gear people family compass saga lore battle menu`
   - modes: `dark light`
3. `node shots.js` takes every main screen in both sizes and both modes, and reports script errors and pages that are too wide.

The demo uses a made-up saga. The AI game master is not needed.

## Rules that must hold
- Two sizes only: **390x844** (folded) and **840x900** (unfolded).
- Dark mode is the default (`:root[data-mode=dark]`). Light mode must look just as good.
- Folded: the story is on top and the chosen card is below it. Unfolded: the card is on the left and the story on the right.
- The menu bar stays at the bottom.
- The strip on the right of the choices (`--lane`, dashed line) is a thumb lane for scrolling. No buttons there.
- Keep the Forward / Look / Talk / Do menu, and Fight / Charm / Run / Look in battle.
- The story text is the most important thing: at least 16px, calm background, strong contrast.
- Buttons are at least 44px high. No sideways scrolling, except in the menu bar.
- Never hide a button, a number or a text. No new fonts, no outside links, no `@import`.
- No Christian or modern motifs, and no horned helmets.

## Colours (use the variables)
`--bg` page, `--bg2` card, `--card` inner box, `--line` border, `--ink` text, `--mute` quiet text, `--gold` accent, `--wood` and `--wood2` frame and headings, `--frost` green, `--bad` red.
Fonts: "Grenze Gotisch" for headings; keep the body font as it is.

## Pictures already in the game
- `img/ui/`: `logo`, `banner`, `divider`, `linen` (texture), corner knots `c_tl c_tr c_bl c_br`, `card_frame`, `button_frame`, `start_p`, `start_l` (all `.webp`)
- `img/ic/`: menu and button icons. `img/stat/`: abilities, health, silver, XP. `img/gear/`: equipment.
- `img/place/`: 36 places (set by the game in `--place`). `img/npc/`, `img/foe/`, `img/face/`, `img/av/`: people, foes, gods and heroes.

## Main parts of the page
| Selector | What it is |
|---|---|
| `#vStart`, `#vCreate`, `#vGame` | start screen, hero creator, game |
| `.panel` | a card with a wooden frame and corner knots |
| `.sband`, `#gTitle` | place picture with logo, title banner |
| `.log`, `.e`, `.e.me` | story text, one entry, the player's own move |
| `.dicebox`, `.roll`, `.die` | dice results |
| `.sdiv` | divider above the choices |
| `.optrow button.adv`, `.exp` | choice buttons |
| `.ngrid .bbtn` | Forward / Look / Talk / Do, and the battle menu |
| `#vGame .rail` | bottom menu bar |
| `.side .box`, `.side .box>h3` | the chosen card and its green ribbon heading |
| `.hhead`, `.hrow`, `.heq`, `.trl` | hero card: top, abilities, equipment, traits |
| `.modal` | the Menu window |
