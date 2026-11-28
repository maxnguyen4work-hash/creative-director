# Gallery: every animation and graphic in the studio

The menu the Creative Director shows Max **every time**, before the ideas list (SKILL.md step 4).
Every item has a short **code** so Max can answer "FX07, SC-drum, GN6" and be done.

- Exact names for genres and moves live in [animation-vocabulary.md](animation-vocabulary.md); this file
  lists *everything that can be picked*, including those.
- **Engine** says which build system makes it natively. A crew has one engine per piece
  ([lanes.md](lanes.md)). An item from another engine is still pickable, but it is marked **↻ port**
  (rebuilt in the piece's engine: more build time, say so) or **✗** (doesn't fit: wrong aspect, needs
  footage the piece doesn't have, or spends credits Max hasn't OK'd).
- Engines: **R-EFE** = Remotion in `editorial-film-edit` (`fx.tsx`, creator system) · **R-CM** = Remotion in
  `claude-motion-design` · **GE** = `ghost-editor` · **HTML** = HTML page captured to mp4
  (`explainer-genres`, `web-sims`, `motion-effects`, motion-graphics-skills) · **HF** = HyperFrames ·
  **3JS** = Three.js (`title-sequence-3d`) · **AI** = generated, spends credits.
- **Proof** = a file or composition Max can watch. `—` means no demo yet: say so if he picks it.

Paths below are relative to `DS/` (`Skills/Design Studio/`).

---

## GR · Creator-reel graphics (Hồng Phương system, Max's reel default)

Engine R-EFE. Source: `2 - Edit Footage/editorial-film-edit/references/creator-style.md`.

| Code | Name | What it is | Use for |
|---|---|---|---|
| GR1 | Hook title lockup | 2–3 stacked lines above the head from frame 0: small sans + chunky keyword + serif-italic accent | every reel's hook / cover |
| GR2 | Always-on subtitle | one line ≤5 words, lower-middle, whole video | default captions |
| GR3 | Section lockup | small sans + big serif-italic phrase above the head at each new idea | chaptering a list or framework |
| GR4 | Keyword stack | small line + huge gold keyword (+ serif line) replaces the subtitle | focus keywords, punchlines |
| GR5 | Light UI / infographic card | full-screen near-white card: icon or UI mockup, pill, one big number/word | one idea that needs a picture |
| GR6 | Pill label | rounded highlight box behind a short label | tags, "Trước đây / Bây giờ" |
| GR7 | Stickers | die-cut stickers (mascot, app logo, sparkles ✦) popping beside the title | playful accents, covers |
| GR8 | Floating thumbnails | screenshots float around the head as proof | "I did this" proof |
| GR9 | Framework summary card | closing card that recaps all ideas as one framework | ending an explainer reel |
| GR10 | FxTag pill | small "01 · Name" numbered pill | tutorial / listicle reels only |

## FX · Presenter effects (`fx.tsx`, 16)

Engine R-EFE. Detail and sound cues: `2 - Edit Footage/editorial-film-edit/references/effects-library.md`.
Proof: composition `FxDemo` in `VideoEdits/viral-edit-01/project` (4 s each; 11–16 from 40 s).
"Back" = needs a person cutout (`scripts/cutout.py`).

| Code | Name | What it is | Use when the line… | Layer |
|---|---|---|---|---|
| FX01 | OrbitCarousel | 3D sphere of ~34 tiles spinning around the head | lists *many* examples / proof | back + front |
| FX02 | VisionCarousel | cards whip one by one, fast-slow | flips through 5–8 big examples | back + front |
| FX03 | BarChartRace | bars race, ranks swap, leader turns gold | compares players over time | overlay |
| FX04 | LineGraph | line draws, points pop with values | growth / trend, one series | overlay |
| FX05 | ExplodedStack | isometric phone, layers lift apart with labels | what something is made of | overlay |
| FX06 | DeviceSplay | phone/tablet/poster fan out from behind the head | one message across formats | overlay |
| FX07 | ConstellationHub | core node, 3–6 branches light gold on their word | one idea with branches | overlay |
| FX08 | HeadlineWall | scrolling headline pills behind the presenter | "everyone is talking about X" | back only |
| FX09 | DoodleOutline | boiling line-art outline + crown/stars/"wow!" | playful or emotional beat | back |
| FX10 | Checklist | rows slide in, boxes tick gold on their word | steps, to-dos | overlay |
| FX11 | CouchWall | 4×3 thumbnail wall with play counts | proof of results / portfolio | back only |
| FX12 | ChatDrop | drop zone, clips fly in, command types | tool demo | back only |
| FX13 | ZoomThrough | gold target, rush ×6 with blur and streaks, flash cut | move between two ideas | transition |
| FX14 | PaperCut | scrapbook paper, cut-out letters, presenter as sticker | land one word/number playfully | back + front |
| FX15 | Vertigo | dolly-zoom tunnel, lines turn gold on the punch | the twist / "aha" / hard close | back only |
| FX16 | GlassType | 3D glass word behind the head, sheen | one big premium keyword (4–8 letters) | back only |

## GN · Faceless genres (`explainer-genres`, whole-clip looks)

Engine HTML. Proofs: `3 - Make From Scratch/explainer-genres/samples/<name>.mp4`. Moves inside them: see MV.

| Code | Name | What it is | Pick when the line… | Proof |
|---|---|---|---|---|
| GN1 | Count Stack | hero object + stack of real objects dropping, counter ticks | gives a number people can't feel | `count-stack.mp4` |
| GN2 | Toon 3D | big-head clay character, impact ripple, camera dive (character looks toy-like from code) | "how does this actually work?" | `toon-3d.mp4` |
| GN3 | Line Metaphor | black void, thin white lines, one travelling dot, one lowercase line | a belief or quiet truth | `line-metaphor.mp4` |
| GN4 | Hard Hat Cartoon | big-head toon people on stick limbs, era tag, magnifier, "!" pop | a surprising true story | `hard-hat-cartoon.mp4` |
| GN5 | Night Route | isometric night city, glowing route, tail cam, ETA card, pin drop | journey, delivery, roadmap | `night-route.mp4` |
| GN6 | Hockey Stick | white page, flat line explodes up a fixed axis, huge number | compounding / exponential | `hockey-stick.mp4` |
| GN7 | Prompt Reveal (wrapper) | chat box types a command, dither card resolves into the clip | "AI made this", tool demo | `dither-reveal.mp4` |
| GN8 | Six-Up Finale (wrapper) | all clips replay in a labelled grid, then CTA | closing a listicle | `six-up.mp4` |

## CO · Cutout effects on the speaker (`ghost-editor` `cutout_fx.py`)

Engine GE. Detail: `2 - Edit Footage/ghost-editor/references/cutout-fx.md`. In an R-EFE reel these are ↻ port
(the matte comes from `editorial-film-edit/scripts/cutout.py`).

| Code | Name | What it is | Use for |
|---|---|---|---|
| CO1 | bg-swap | new still/video background behind the speaker, light wrap | change of place or world |
| CO2 | bg-blur | background racks out of focus (portrait mode) | focus on what he says |
| CO3 | selective | speaker in colour, world in B&W / noir / film | "only this matters" |
| CO4 | spotlight | background dims, warm pool of light behind the head | confession, serious line |
| CO5 | sticker | freeze frame becomes a die-cut sticker, pops, wiggles, drops back | playful punchline |
| CO6 | neon | neon tube traces the silhouette | hype, night, energy |
| CO7 | clones | three time-offset copies side by side | "me, me and me" jokes, options |
| CO8 | pop | video shrinks into a phone/card, head breaks out over the bezel | frame break, cover story |
| CO9 | sandwich / behind words | giant words behind the head, in front of the body, or through it | 2–4 biggest words (pop style) |
| CO10 | thumb | 9:16 cover + 16:9 thumbnail from the sharpest frame | covers |

## SC · Scenes and cards (`ghost-editor` scene kinds)

Engine GE. Detail: `2 - Edit Footage/ghost-editor/references/reel-json.md`. In an R-EFE reel: ↻ port.

| Code | Name | What it is | Use for |
|---|---|---|---|
| SC-big | Big card | text slam, optional count-up | a number or claim |
| SC-chips | Chips | one chip (text/icon/logo) per spoken word | lists of names/numbers |
| SC-strike | Strike | text struck through | "not X", a myth |
| SC-quote | Quote | header + lines, one big | what someone told him |
| SC-list | List + stamp | lines, then a stamp with buzzer | a list he then dismisses |
| SC-emoji | Emoji | Fluent emoji beside the head | a feeling |
| SC-logo | Logo | one brand logo lands alone | a product or company |
| SC-meme | Meme | meme clip/image from the library | punchline (meme style) |
| SC-title | Display title | giant uppercase words above the head | hook words |
| SC-card | Pill card + cursor | centred text, tilted pill, a cursor clicks it | CTA, "click here" moments |
| SC-stats | Stat badges | glass ring badges land big, shrink into a row | 2–4 stats |
| SC-fly3d | Fly-through words | words in 3D space, camera dollies through | a list as a journey |
| SC-image | Image push | full-bleed still with slow push (AI still or stock) | B-roll still |
| SC-broll | B-roll / split | clip full or top-half split over the speaker | real footage cutaway |
| SC-ui | UI window | dark terminal/app, prompt types, results tick | product / AI launch |
| SC-device | Phone | phone frame rises, image or mini chat inside | the product answering |
| SC-kinetic | Kinetic type | full-screen word-by-word type, speaker in round PiP | hooks, manifestos |
| SC-word | Word resolve | 1–3 words resolve from blur on a shader bg | Clean OS beats |
| SC-sentence | Sentence ink | words ink in as spoken, hero word stays | the key sentence |
| SC-diagram | Diagram | nodes and marker lines draw on white | how parts connect |
| SC-panel | Screen panel | screen recording band above the eyes | tool tutorial |
| SC-hook | Icon hook | icon rows around a strip title | first frame hook |
| SC-step | Step tag | "[Step n]" + title + icons under the chin | numbered steps |
| SC-cta | Comment CTA | "Comment 'WORD' for the prompt" | lead magnet close |
| SC-aside | Aside | italic joke line above the head | spoken jokes |
| SC-drum | Word drum | words on a 3D cylinder, turns to each spoken word | lists of options |
| SC-scramble | Scramble | glyphs cycle and lock left to right | reveal, hacker feel |
| SC-flipstack | Flip stack | one card per word flips onto a messy pile | piling reasons |
| SC-headline | Brush headline | words rise, brush mark draws under/strikes key words | the thesis line |
| SC-spring | Spring title | letters drop on a squash-and-stretch spring | section titles ("PART TWO") |
| SC-endcard | End card | title, line, url | the close |

## RC · Full-look packs (`ghost-editor` styles and recipes)

Engine GE. Picking one sets the whole reel's grammar, so pick at most one. Detail:
`2 - Edit Footage/ghost-editor/references/styles.md` and `recipes/<name>/README.md`.

| Code | Name | Look |
|---|---|---|
| RC-clean | clean | bold captions, accent word, snap zooms, no scenes |
| RC-editorial | editorial | lowercase blur-in captions, pill tags, full-screen data scenes |
| RC-meme | meme | outline captions, emoji/memes, chips, big cards |
| RC-cinematic | cinematic | film grade, grain, B&W stills, glowing serif keywords |
| RC-launch | launch | dark UI windows, typed prompts, phones, glitch cuts |
| RC-kinetic | kinetic | full-screen word-by-word type, round PiP |
| RC-pop | pop | giant words behind the speaker, hot colour boxes |
| RC-caption-news | Caption News | huge captions slammed on word onsets, keyword on a honey block |
| RC-clean-os | Clean OS | the idea as phone-OS UI scenes |
| RC-data-story | Data Story | pencil-drawn charts on cream paper with handwritten notes |
| RC-explainer-vector | Explainer Vector | faceless vector animation with a calm voice ("tree video") |
| RC-halftone | Halftone Dossier | retro print case file, halftone inks, misregistered serif |
| RC-hologram | Hologram HUD | objects scanned into glowing wireframes with target boxes |
| RC-kinetic-doc | Kinetic Doc | B&W archive doc, one red accent, prints and polaroids |
| RC-news | News Package | TV news segment: sting, channel bug, lower third |
| RC-pov | POV Montage | first-person clips cut into a vlog reel |
| RC-product-page | Product Page | tool review laid out like a product page, word pill |
| RC-result | RESULT podcast | podcast-style framed stills edit |
| RC-seoul | Seoul List | fast list reel, numbered places |
| RC-stan | Stan Style | tool tutorial over real screen recordings |
| RC-step-deck | Step Deck | numbered tips, words behind the head, flat word cards |
| RC-swiss | Swiss Grid | 6-column Swiss typography, one red protagonist |
| RC-tactile | Tactile Paper | newspaper pages fold, 8 fps stop-motion, paper foley |
| RC-telestrator | Telestrator | freeze and draw on the footage like football analysis |
| RC-whiteboard | Whiteboard | marker board top half, speaker bottom half |

## DT · Data and numbers

| Code | Name | Engine | What it is | Proof |
|---|---|---|---|---|
| DT1 | Chart morph loop | HTML (`animated-chart`) | bars become a line, count-up, before/after; loops for LinkedIn | — |
| DT2 | Milestone starfield | HTML (`milestone-reveal`) | points drift, pull into the real number, line draws | — |
| DT3 | Hockey Stick | → GN6 | full-screen exponential shock | `hockey-stick.mp4` |
| DT4 | Count Stack | → GN1 | quantity made physical | `count-stack.mp4` |
| DT5 | BarChartRace / LineGraph | → FX03 / FX04 | chart overlay on the presenter | `FxDemo` |
| DT6 | Stat badges | → SC-stats | 2–4 stats on glass rings | — |
| DT7 | Pencil chart | → RC-data-story | hand-drawn chart pinned with notes | — |

## ME · Looping UI motion effects (`motion-effects`, 16)

Engine HTML, 8 s loops, cut to ~1.4 s for a reel. Detail: `3 - Make From Scratch/motion-graphics-skills/skills/motion-effects/`.

| Code | Name | Use when you… |
|---|---|---|
| ME01 | Button → player | add a "watch the demo" moment |
| ME02 | Search → results | show what people find |
| ME03 | Card → workspace | announce a feature: a card becomes the editor |
| ME04 | Tabs → panels | compare plans or options |
| ME05 | Chart morph | drop a weekly result into a post |
| ME06 | Dashboard zoom | pull the one KPI out of a dashboard |
| ME07 | Spring stack | show three offers / cases in turn |
| ME08 | Magnetic dock | show tools or integrations |
| ME09 | Masked type | reveal a name or headline |
| ME10 | Elastic type | title card for an event or podcast |
| ME11 | Text → layout | a headline becomes a cover |
| ME12 | Image reveal | tease a drop, then the photo |
| ME13 | Perspective shift | layers of a service or stack |
| ME14 | Glass focus | make people read one line of a report |
| ME15 | Flowing paths | one piece of content feeding several channels |
| ME16 | Particle logo | close on the mark |

## TI · Titles, openers and 3D

| Code | Name | Engine | What it is | Note |
|---|---|---|---|---|
| TI1 | Cinematic 3D title | 3JS (`title-sequence-3d`) | camera through a lit scene (e.g. rainy neon street), title lands, 8–15 s | |
| TI2 | Canopy Part Title | HF block | leaves sweep and part to reveal the headline, 12 s | 16:9 only |
| TI3 | Code Slice Hero | HF block | tiled headline flips cell by cell under a cursor | 16:9 only |
| TI4 | Cuboid Carousel | HF block | bevelled cuboids ride a wave as a card carousel | 16:9 only |
| TI5 | Frost Camera Orbit | HF block | ice logo breaks apart, reforms into text, 22.5 s | 16:9 only |
| TI6 | Glass Shard Title | HF block | glass shards fly through fog and tile into the headline | 16:9 only |
| TI7 | Orbit Card | HF block | one feature card orbits a dot sphere | 16:9 only |
| TI8 | Wireframe Portal Title | HF block | wireframe portal bursts, title comes through, letters swap | 16:9 only |
| TI9 | Animated cover loop | HTML (`loop-cover`) | newsletter/blog cover where one element moves, seamless GIF | 896×640 |

HF blocks live in `4 - Engines/hyperframes/registry/blocks/`. In a 9:16 reel they are ✗ unless reframed (`reel-export`).

## TR · Transitions

| Code | Name | Engine | What it is |
|---|---|---|---|
| TR1 | Hard cut | any | the default between beats |
| TR2 | Punch-in / snap zoom | any | fast digital zoom on the speaker |
| TR3 | ZoomThrough | → FX13 | rush through a gold target, flash cut |
| TR4 | Card expand | HTML | rounded card grows to full bleed |
| TR5 | Dither resolve | HTML | ordered dots clear into the picture |
| TR6 | Whip | R-EFE (FX02 rhythm) | fast whip-and-hold between cards |
| TR7 | Inverse zoom-through | HF (`cut-the-curve`) | pull back out of the shot into the next |
| TR8 | Cut-the-curve | HF | velocity-matched cut mid-motion |
| TR9 | Waterfall cut / entry | HF | staggered cascade into the next scene |
| TR10 | Rack-focus blur-cut | HF | blur out, cut, focus in |
| TR11 | Glitch | GE (`launch`) | digital glitch cut |
| TR12 | Page fold | GE (`tactile-paper`) | real paper page turn |

## SM · Simulations, 3D and one-shape B-roll

| Code | Name | Engine | What it is |
|---|---|---|---|
| SM1 | Agent / swarm sim | HTML (`web-sims`) | many agents or particles acting out an idea |
| SM2 | 3D machine | HTML (`web-sims`) | a 3D object or machine that works, camera orbits |
| SM3 | Fly-through | HTML (`web-sims`) | camera flies through a built 3D world |
| SM4 | One-shape B-roll | R (`motion-broll`) | one element morphs on the speaker's words, never cuts, cursor-driven |
| SM5 | Oversized cursor | HF (`oversized-cursor`) | big macOS cursor drives a UI action |

## AI · Generated and sourced pictures (ask before spending)

| Code | Name | Cost | What it is |
|---|---|---|---|
| AI1 | Higgsfield video insert | credits | generated cinematic B-roll clip (Kaye-style) |
| AI2 | Higgsfield character | credits | real-looking character, e.g. to fix Toon 3D (GN2) |
| AI3 | AI still B-roll | API cost | `ghost-editor/scripts/broll_gen.py` still, framed (polaroid, card) |
| AI4 | Stock video | free | Pexels / Mixkit clip via `broll_fetch.py` |
| AI5 | Archive picture | free | Wikimedia Commons via `wikimedia_fetch.py` |

## HF · HyperFrames library (generated, not listed here)

Every block (210) and component (237) in `4 - Engines/hyperframes/registry/`, with code `HF-<name>`
(e.g. `HF-data-chart`, `HF-blur-in`). `tools/build_gallery.py` reads the registry directly, so this
section is always complete and is never typed by hand. In the visual page, 147 play a hosted preview
and the rest run their own page live on hover. In the chat menu, show it as one line per group with
its count, plus any starred HF picks. Engine HF; most are 16:9.

## MV · Moves (inside any genre or effect)

Names only; meanings in [animation-vocabulary.md](animation-vocabulary.md#moves-name-them-inside-a-genre).
Drop and settle · Tick on contact · Number run · Fixed axis · Draw-on · Tail cam · Pin drop · ETA card ·
Punch-in dive · Slow push-in · Impact ripple · Syllable mouth · Magnifier inset · Era tag · Callout pop ·
Boil · Word caption · Lone traveller · Starfield release · Dither resolve · Card expand · Seamless sweep.

---

## Keeping this file whole

Whenever an effect, scene kind, recipe, block or genre is added to any Design Studio skill, add its row
here in the same change (new code at the end of its section; never renumber old codes, Max may
remember them). The CD's studio scan (SKILL.md step 1) flags anything it finds that has no row.

After any edit to this file, rebuild the visual page: `py -I tools/build_gallery.py` (from the
creative-director folder). It writes `gallery.html`. To give an item a playable demo, put a short
mp4 in `gallery-media/` (or point at an existing sample) and add it to `DEMOS` in the script.
