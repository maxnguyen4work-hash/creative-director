# Lanes: one owner per job

When two skills could do the same job, this table decides. A crew has **one owner per job per piece**. Don't load a second skill for a job already owned, and don't mix engines inside one piece. Max naming a skill overrides this table.

## Footage

| Job | Owner | Use the other only when |
|---|---|---|
| Talking-head reel | `editorial-film-edit` | Messy raw take or non-Think Tank reference: `ghost-editor`. It then owns the whole edit, including captions, scenes and sound |
| Long video to clips | `claude-shorts` | Each picked clip needs a full reel look: then `editorial-film-edit` per clip |
| Graphics on a finished cut, no re-edit | `talking-head-recut` | One-shape B-roll timed to words: `motion-broll` |
| Effects on a presenter | `fx.tsx` in `editorial-film-edit` | Inside a ghost-editor reel: its own scenes. Never both |
| Person cutout | `scripts/cutout.py` in `editorial-film-edit` | Hair, hands or a product it can't handle: `object-separation` |

## No footage

| Job | Owner | Not these |
|---|---|---|
| One fact, 5–10 s, named look | `explainer-genres` | |
| Simulation, swarm or 3D machine | `web-sims` | `explainer-genres`, even though both render from HTML |
| 30–60 s explainer with the torn-paper look | `vox-explainer` | |
| 30–60 s explainer from an article, look still open | `faceless-explainer` | |
| Story with a hand-made art style and score | `animate` | |
| Idea short in Max's Remotion look | `claude-motion-design` | |
| Looping post of one UI or type effect | `motion-effects` | `fx.tsx`, which needs a presenter |

## Product and launch: pick by what Max has

| He has | Length | Owner |
|---|---|---|
| Mac app, wants the Apple look | any | `apple-launch-film` |
| Real screens and one launch sentence | 30–45 s | `launch-video` |
| Only a URL or brief | any | `product-launch-video` (HyperFrames) |
| UI motion reel, logo sting, Dribbble-style piece | short | `product-launch-motion` |
| Workflow told by one travelling element | 10–30 s | `explainer-engaging` |
| Hype cut on the beat | 12–20 s | `explainer-high-energy` |
| Full product demo | 45–90 s | `explainer-default` |

## Numbers

| Job | Owner |
|---|---|
| Full-screen shock in a reel | `explainer-genres` (Hockey Stick, Count Stack) |
| Chart overlay on a presenter | `fx.tsx` (`LineGraph`, `BarChartRace`) |
| Looping LinkedIn or newsletter chart | `animated-chart` |
| Milestone number | `milestone-reveal` |

## Finishing

| Job | Owner | Use the other only when |
|---|---|---|
| Sound | `sound-design` | Max wants real recorded SFX: `sound-effects`. HyperFrames piece: `hyperframes-audio`. Ghost-editor piece: its own mix |
| Captions | The director's own skill | Plain burn-in on an existing file: `ffmpeg-skill`. Designed captions, footage untouched: `embedded-captions`. Inside a Remotion build: `remotion-captions` |
| Cut, trim, loudness, sync, transcode, platform export | `ffmpeg-skill` | Layout must be rebuilt for 9:16 (headline, logos): `reel-export`, then `ffmpeg-skill` checks it |
| Visual review | `review-loop` | |

## Prompts and references

| Job | Owner |
|---|---|
| Rough idea to a build brief for Claude Code | `motion-brief-writer` |
| Write a Claude Motion prompt | `motion-prompt-writer` |
| Reference video to a Claude Motion prompt | `reference-to-motion` |
| Rebuild a reference reel, with footage | `ghost-editor` |
| Rebuild a reference reel, full AI pipeline | `OpenMontage`, last resort. It is the heaviest and most expensive |

## Taste and engines

| Medium | Taste | Engine |
|---|---|---|
| Video, default | `claude-motion-design` | Remotion (`remotion-*` plugin, live) |
| Video, only when the owner above is a HyperFrames skill | `hyperframes-animation`, `hyperframes-creative` | HyperFrames |
| Web or app UI, not video | `ui-motion-design` | `motion-dev-animations`, `gsap-*` |
