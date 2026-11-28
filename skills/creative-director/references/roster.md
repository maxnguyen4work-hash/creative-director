# Director roster

Each director is a look plus a way of working. "Crew" is the skill(s) that do the work;
paths are relative to `DS/` (the Design Studio folder). **Live** = loadable with the
Skill tool today; otherwise Read the SKILL.md from the library.

`DS/` has four folders, split by what Max starts with: `1 - Direction` (this skill,
`storyboard`), `2 - Edit Footage` (he has footage), `3 - Make From Scratch` (no
footage), `4 - Engines` (Remotion, HyperFrames, GSAP, Motion, FFmpeg toolkits the
others run on). A new skill goes into one of these four; don't add folders.

When two skills could do one job, [lanes.md](lanes.md) names the owner. Every crew below
starts with the `storyboard` skill (live): ideas list, Max's OK, board,
Max's OK, then build. Every video shows focus keywords on screen, and animation is
optional.

## Directors for Max's own footage

### Hồng Phương creator reel (Max's default for reels)
- **Signature:** hook title lockup from frame 0, always-on one-line subtitle, serif-italic
  section lockups, gold keyword stacks, light UI cards, pills, stickers, snappy 0.24 s
  pop-ins, hard cuts, bright clean footage. Rendered in Think Tank colours.
- **Effects menu:** 16 explainer effects (orbit, vision, bar race, line graph, exploded stack, device splay, constellation, headline wall, doodle, checklist, couch wall, chat drop, zoom-through, paper cut, vertigo, glass type) in `editorial-film-edit/references/effects-library.md`.
  Offer them in the ideas list, one per idea at most, and only where the focus keyword
  alone can't explain the idea. Plain beats with a strong keyword are fine.
- **Best for:** talking-head reels for IG, TikTok, Threads; teaching and personal story.
- **Crew:** `editorial-film-edit` (live, default mode) → `review-loop` (live) →
  `sound-design` (live).
- **Avoid when:** there is no presenter, or Max wants a cinematic or ad look.

### Kaye Claude Motion overlay
- **Signature:** raw talking head plus designed motion graphics and generated B-roll on
  top, magazine paper-cutout or gradient look, captions mapped to the script.
- **Best for:** premium-looking explainers and sponsored-style breakdowns; LinkedIn.
- **Crew:** `editorial-film-edit` (live; "Brief and revision rounds" section) for the
  edit, `claude-motion-design` (live) for the graphics taste, optional Higgsfield B-roll.
  Method: [kaye-playbook.md](kaye-playbook.md) part A.
- **Avoid when:** Max wants the fast, playful reel feel (use Hồng Phương).

### Archival editorial
- **Signature:** grain, bloom, paper, B&W, archival objects, slow masks and splits.
- **Best for:** reflective, historical or nostalgic pieces.
- **Crew:** `editorial-film-edit` archival mode (live; only on request).

### Talking-head recut (HyperFrames)
- **Signature:** kinetic titles, lower-thirds, data callouts, quotes, picture-in-picture,
  synced to the transcript, on 16:9, 9:16 or 4:5.
- **Crew:** `4 - Engines/hyperframes/skills/talking-head-recut` (library) with
  `hyperframes` core skills; or `2 - Edit Footage/motion-graphics/skills/motion-broll`
  for one-shape morphing B-roll timed to the words.

### Ghost Editor reel (raw take with retakes → finished reel)
- **Signature:** picks the best take of each sentence, trims pauses, face-safe
  word captions, motion scenes on the spoken word, mixed SFX. 19 named styles
  (Clean OS, Seoul list, RESULT, Whiteboard, Swiss Grid, Data Story…) plus 7 presets.
  Can copy the look of a reference reel.
- **Best for:** messy phone recordings, or "make it look like this video" when the
  reference is not Hồng Phương.
- **Crew:** `ghost-editor` (live; `2 - Edit Footage/ghost-editor`). One fresh helper per
  reel, as its SKILL.md says.
- **Limits on this PC:** built for Mac; the macOS caption-OCR check won't run on
  Windows. Needs system ffmpeg, Whisper and its `library_restore.py` assets; Gemini key
  optional (sends frames to Google, ask Max first).
- **Avoid when:** Max wants his Think Tank reel look (use Hồng Phương).

### Long video → Shorts
- **Signature:** transcribes a podcast or long video, scores segments, Max picks,
  boundaries snap to audio, Remotion animated captions (Bold / Bounce / Clean).
- **Best for:** cutting several clips from one long recording.
- **Crew:** `claude-shorts` (live, skill name `shorts`; `2 - Edit Footage/claude-shorts`).
  Needs ffmpeg and a faster-whisper venv (`~/.shorts-skill`).

## Directors with no footage

### Explainer genres (six faceless reel looks)
- **Signature:** one idea, one genre, 5–10 s each: Count Stack, Toon 3D, Line Metaphor, Hard Hat Cartoon, Night Route, Hockey Stick, plus the Prompt Reveal wrapper. Exact names and moves: [animation-vocabulary.md](animation-vocabulary.md).
- **Best for:** faceless reels, or a full-screen cutaway inside a talking-head reel.
- **Crew:** `explainer-genres` (live; `3 - Make From Scratch/explainer-genres`) → `review-loop` → `sound-design`.
- **Limits:** Toon 3D characters look toy-like from code; a real look needs a rigged model or Higgsfield credits (Max's budget OK).

### Kaye AI film
- **Signature:** cinematic generative story or spec commercial; locked characters via
  character, location and prop sheets; 480p drafts then upscale; directed in words
  (camera, emotion, physics); live credit tracker.
- **Best for:** spec ads for brands, viral cinematic reels, movie-moment recreations.
- **Crew:** [kaye-playbook.md](kaye-playbook.md) part B (Claude writes prompts,
  Higgsfield generates). Edit with `editorial-film-edit` or Premiere/CapCut.
- **Cost:** spends Higgsfield credits. Get Max's budget OK first.

### Claude-motion short (Max's Remotion repo look)
- **Signature:** Instrument Serif display, one coral accent, grain, persistent objects,
  one hero moment, `timeline.json` beats.
- **Best for:** short idea-explainer clips for X and LinkedIn.
- **Crew:** `claude-motion-design` → `review-loop` → `sound-design` (all live; repo
  `3 - Make From Scratch/claude-motion`), `web-sims` (live) for simulations or 3D.

### Apple launch film and product launches
- **Signature:** thin menu bar, notch growing into widgets, gradient wallpapers, one
  caption per scene; or a 30–45 s SaaS launch with real screens and a CTA.
- **Crew:** `3 - Make From Scratch/motion-graphics-skills/skills/apple-launch-film`,
  `launch-video`, run `brand-intake` first. UI-heavy reels:
  `3 - Make From Scratch/product-launch-motion`. URL or brief to promo:
  `4 - Engines/hyperframes/skills/product-launch-video`. Short promos:
  `3 - Make From Scratch/motion-graphics-skills/skills/explainer-default | explainer-engaging |
  explainer-high-energy`. (Library.) Which one wins: [lanes.md](lanes.md).

### Vox explainer
- **Signature:** torn paper, halftone, bold condensed type, motion on twos, 30–60 s.
- **Crew:** `3 - Make From Scratch/motion-graphics-skills/skills/vox-explainer` (library).
  Alternative: `4 - Engines/hyperframes/skills/faceless-explainer`.

### Procedural animated short
- **Signature:** single-file canvas animation with a synthesised score; styles such as
  cut paper, crosshatch ink, riso print, sketchbook, manim.
- **Crew:** `3 - Make From Scratch/animate/plugins/animate/skills/animate` (library).

### Data loop
- **Signature:** looping chart, counting number or milestone reveal; values exact.
- **Crew:** `3 - Make From Scratch/motion-graphics-skills/skills/animated-chart`,
  `milestone-reveal`, `loop-cover`, `newsletter-promo` (library). Start with
  `motion-brief-writer` if the idea is rough.

### Cinematic 3D title
- **Crew:** `3 - Make From Scratch/motion-graphics-skills/skills/title-sequence-3d` (Three.js),
  or HyperFrames registry blocks via `hyperframes-registry`.

### OpenMontage production (reference reel → new video, full pipeline)
- **Signature:** breaks down a reel Max likes (hook, pacing, scenes, style) and
  rebuilds a new one; 12 pipelines from explainer to avatar video, AI assets plus
  Remotion.
- **Crew:** `3 - Make From Scratch/OpenMontage` (library, not linked). It is a project
  with ~50 skills of its own (its own `remotion`, `ffmpeg`…), so it runs in its own
  session with that folder as the working directory; its `AGENT_GUIDE.md` routes.
  Many pipelines call paid APIs (ElevenLabs, HeyGen, FLUX…): get Max's budget OK first.
- **Avoid when:** a live skill already covers it; it's the heaviest option.

### Music-driven video
- **Crew:** `4 - Engines/hyperframes/skills/music-to-video` (lyric video,
  slideshow, kinetic promo).

## Support crew (used inside any director)

| Need | Skill |
|---|---|
| Turn references into a Claude Motion prompt | `3 - Make From Scratch/motion-graphics-skills/skills/reference-to-motion`, `motion-prompt-writer` |
| Brand and motion rules for a new client | `3 - Make From Scratch/motion-graphics-skills/skills/brand-intake` |
| Vertical export for Reels/TikTok | `3 - Make From Scratch/motion-graphics-skills/skills/reel-export` |
| Cut subject from background | `2 - Edit Footage/motion-graphics/skills/object-separation` |
| Sound pass | `sound-design` (live) or `2 - Edit Footage/motion-graphics/skills/sound-effects` |
| Captions | `remotion-captions` (live), HyperFrames `embedded-captions` |
| Remotion how-to | `remotion-best-practices` and family (live) |
| Visual self-review | `review-loop` (live) |
| Quick local cut, silence removal, reframe 9:16, loudness, platform export | `ffmpeg-skill` (live; `4 - Engines/ffmpeg-skill`, needs system ffmpeg 6.1+) |
| Web/app animation (not video) | `4 - Engines/motion-dev-animations-skill`, `4 - Engines/gsap-skills`, taste in `4 - Engines/motion-design-skill` (`ui-motion-design`) |
