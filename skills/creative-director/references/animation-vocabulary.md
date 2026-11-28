# Animation vocabulary: names to call out

Use these exact names in treatments, ideas lists and briefs, so Max and the crew picture the same thing. Name the **genre** for the whole clip, then the **moves** for what happens inside it.

> Example call: *"Hockey Stick, 8 s: fixed axis, number tick, gold end dot. Open with a Prompt Reveal. Focus keyword LÃI KÉP lands on the last doubling."*

Studied on 2026-11-03 from a reel by Artem Novitckii (Facebook, [reel 1020222547773576](https://www.facebook.com/reel/1020222547773576)). His six skills are gated behind a comment, so these were rebuilt from frame study, on our own topics and in Think Tank colours. Crew and code: `3 - Make From Scratch/explainer-genres` (live skill `explainer-genres`).

## Genres (whole-clip looks, no presenter needed)

| Call it | His slash name | Pick it when the line… | What the viewer sees | Proof | Build match |
|---|---|---|---|---|---|
| **Count Stack** | `/breakdown` | gives a number people can't feel: "10 viên đường" | One hero object beside a stack of real objects that drop one by one; counter ticks on contact; seamless single-colour studio | `count-stack.mp4` | Close. Glass has no true refraction |
| **Toon 3D** (Zach D Films look) | `/zach-d-films` | asks "how does this actually work?" about a physical thing | Big-head clay character talking to camera, an event hits, camera dives in, the hidden force glows on the object | `toon-3d.mp4` | **Partial.** Ripple and dive work; a code-built character looks toy-like. See below |
| **Line Metaphor** | `/minimalistic-graphics` | states a belief or quiet truth: "không có đường tắt" | Black void, thin white lines, one dot on a journey, one small lowercase line | `line-metaphor.mp4` | Full |
| **Hard Hat Cartoon** | `/stick-figure` | tells a surprising true story from history or science | Big-head toon people on stick limbs, flat set, era tag, magnifier inset, "!" pop, word captions | `hard-hat-cartoon.mp4` | Close. Own characters, same grammar |
| **Night Route** | `/map-route` | is about a journey, delivery, distance or roadmap | Isometric 3D city at night, glowing route draws itself, tail cam, ETA card counts down, pin drops | `night-route.mp4` | Close. Buildings can briefly hide the route; fix per shot |
| **Hockey Stick** | `/graph` | shows compounding or exponential growth | White page, flat line that suddenly runs up a fixed axis, huge number ticking above | `hockey-stick.mp4` | Full. Values are exact |

Wrapper for any genre:

| Call it | Use when | What the viewer sees | Proof | Build match |
|---|---|---|---|---|
| **Prompt Reveal** | the point is "AI made this" or a tool demo | Chat box types a slash command, card of dither dots resolves into the first frame, card expands to full screen | `dither-reveal.mp4` | Full |
| **Six-Up Finale** | closing a listicle of styles or tips | All clips replay at once in a grid with labels, then the CTA | `six-up.mp4` | Close. Grid only so far; labels and CTA are added per job |

Proofs are in `explainer-genres/samples/`.

**Toon 3D limit:** code gets the camera, ripple and captions, but the character reads as a toy. If the character must look good, say so in the treatment and offer a real rigged model or a Higgsfield character (spends credits, needs Max's budget OK). Line it up on the board as: AI or rigged character plus code-built force overlay.

## Moves (name them inside a genre)

| Move | Meaning | Don't confuse with |
|---|---|---|
| **Drop and settle** | Object falls fast, squashes slightly on contact, stops dead | A pop-in, which scales up from nothing |
| **Tick on contact** | Counter changes on the frame the object lands, with a small pop | Count-up, which runs smoothly on its own |
| **Number run** | Big value computed from time every frame, so every digit changes | Tick on contact |
| **Fixed axis** | Scale never changes, so the line is flat then explodes. This is the shock of Hockey Stick | Rescaling axis, which keeps the curve looking the same and kills the shock |
| **Draw-on** | Line or route grows from its start, with a live head dot | Wipe, which only reveals a finished shape |
| **Tail cam** | Camera follows the head of the route at a fixed yaw, so the map never whips | Fly-through, at street level |
| **Pin drop** | Marker falls and overshoots on arrival | |
| **ETA card** | Small dark UI card that counts down, then flips to "Đã tới" | Lower third |
| **Punch-in dive** | Fast eased camera move from wide to the detail, right after the hit | Slow push-in |
| **Slow push-in** | Barely-felt zoom through a whole beat | Punch-in dive |
| **Impact ripple** | Red concentric rings spread from the hit point across the object's surface. Shows hidden force | Shockwave on a flat overlay |
| **Syllable mouth** | Open-close jaw on speech pulses. Not real lip sync | Lip sync |
| **Magnifier inset** | Circle grows out of a lens in the scene and shows the key detail large | Picture-in-picture, a rectangle with no link to the scene |
| **Era tag** | Tilted red pill with the year, top left, popped once | Lower third |
| **Callout pop** | Oversized "!" or "?" snaps in beside a head and wiggles | Sticker, decorative and placed anywhere |
| **Boil** | Line art wobbles on threes, hand-drawn feel | Camera shake |
| **Word caption** | 1–3 words at a time, bold white with soft shadow, low centre | Always-on subtitle of the Hồng Phương reel |
| **Lone traveller** | One dot moves through the whole shape, with a faint trail | Particle swarm |
| **Starfield release** | Small points bloom outward at the payoff | Confetti |
| **Dither resolve** | Ordered-dot mask clears cell by cell into the picture | Crossfade, blur-in |
| **Card expand** | Rounded card grows to full bleed as the transition | Zoom-through (fx 13), which rushes through a target |
| **Seamless sweep** | Floor and backdrop are one colour, only the shadow shows the ground | Set with a visible horizon |

## Choosing between neighbours

- A rising number on Max's own talking head: `LineGraph` (fx 04) as an overlay. The full-screen moment: **Hockey Stick**.
- Quantity over time among players: `BarChartRace` (fx 03). One quantity made tangible: **Count Stack**.
- Looping LinkedIn chart: Data loop. Vertical reel beat with a shock: **Hockey Stick**.
- Hand-made art style or a longer story with a score: Procedural animated short (`animate`). A quick fact with a joke: **Hard Hat Cartoon**.
- Mixing is fine: one genre per clip or per idea, plus a Prompt Reveal between clips.

## Rules that still apply

- Every clip goes through the storyboard gate and shows its focus keyword. Line Metaphor's small line can be the keyword, but Max approves it.
- Any number or fact on screen is real and checked, or carries a "số liệu minh hoạ" label.
- Take the idea, not the assets. Never name or imitate a real creator on screen; "Zach D Films look" is studio shorthand only.
