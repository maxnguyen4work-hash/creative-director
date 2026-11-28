# Creative Director for Claude Code

**One entry point for every video, reel or animation. It picks the right style, shows you every effect you could use, then briefs the right skill and reviews the cut.**

If you have many video and motion skills installed (Remotion, HyperFrames, ffmpeg editors, AI video generators…), you end up asking "which one do I use for this?". The Creative Director (CD) answers that. It acts like the creative director of a studio. You tell it what you want; it pitches a **director style**, lets you pick the graphics, writes the brief, hands it to the skill that does the work and judges the result.

---

## Why not just ask the AI to make a video?

Ask a plain AI to "make me a reel about X" and it guesses a style, picks effects for you, and starts rendering before you have agreed on anything. That wastes render time and credits on something you didn't want.

| | Plain AI | Creative Director |
|---|---|---|
| **Style** | Whatever it defaults to | **Pitches one director style and one runner-up**, each with a reason tied to your footage, platform and goal. Styles include creator reel, AI film, Apple-style launch, Vox-style explainer, archival, data loop and procedural animation. |
| **Which tool** | Uses whatever skill it thinks of | **Scans every skill you have installed** each session and picks the right crew. Each job has one owner and each piece one engine, so tools don't overlap. |
| **Effects and graphics** | Chosen for you, invisibly | Shows the **full gallery** with pick codes (e.g. `FX07`), its own ★ picks on top, and a **visual gallery page** with 16 playable demo clips. **You choose.** |
| **Before rendering** | Renders straight away | **Two approval gates:** an ideas list (focus keywords plus every graphic), then a storyboard. Nothing is built or rendered and no credits are spent before both. |
| **Cost** | Surprises | Calls out anything that costs money, such as AI video credits or paid TTS, or that needs missing tools |
| **Quality check** | "Here's your video" | Reviews the cut against the brief: a hook in the first 2 s, one idea per beat, every focus keyword on screen and synced to its word, brand colours, readability at phone size, sound sync and safe zones for TikTok and Instagram covers |
| **Revisions** | Often redoes everything | **Lock and change:** says what stays locked and changes only what you name |

---

## Example

> **You:** `/creative-director` I have a 60-second talking-head clip about "3 habits that made me faster at work". For Instagram Reels.

**1. Intake.** The CD asks at most 3 questions, and only the ones that change the style: what you have, where it goes and how long it is, and what the viewer should feel or do.

**2. Pitch:**
```
Director: Creator reel (fast cuts, title lockups, always-on subtitles, keyword stacks)
          — it's your own talking-head footage, it's for IG, and the goal is "learn"
Runner-up: Claude Motion overlay — if you want it to feel premium and ad-like
Treatment: hook in 2 s with the "3 habits" title → one animated card per habit → end on a framework card
Crew: editorial-film-edit → review-loop → sound-design
Cost and risks: no credits needed; needs ffmpeg + Remotion
```

**3. Gallery menu.** The CD stars its picks, each mapped to a line of your script, for example:
```
★ FX07 ConstellationHub ← "3 habits" — one idea, 3 branches
★ GR4  Focus keywords   ← always on
★ GR9  Closing framework card
```
Below the picks is the full list, marked **native**, **↻ needs a port** or **✗ doesn't fit (why)**. The visual gallery page lets you click cards and copy the codes. You reply "go ★", or with your own codes.

**4. Ideas list, then storyboard.** You approve each in chat. Only then does the chosen skill start building.

**5. Review.** Before you see the cut, the CD checks it against the brief. For example: *"Habit #2 keyword appears 0.4 s late, so I'm re-timing it. The cover title gets clipped on the IG profile grid, so I'm moving it up."*

*Example for illustration only.*

---

## What's inside

```
skills/creative-director/
  SKILL.md                      the CD's flow: scan → intake → pitch → gallery → ideas → storyboard → hand off → review
  references/roster.md          the directors (styles) and the skills that run them
  references/lanes.md           who owns which job, so tools don't overlap
  references/gallery.md         every effect and graphic with its pick code
  references/gallery.html       visual gallery: cards, search, filters, "copy codes"
  references/gallery-media/     16 demo clips (fx01–fx16)
  references/animation-vocabulary.md, kaye-playbook.md
  tools/build_gallery.py        rebuilds gallery.html from gallery.md
```

## Install

```bash
git clone https://github.com/maxnguyen4work-hash/creative-director
cp -r creative-director/skills/creative-director ~/.claude/skills/
```

Restart Claude Code. Then type `/creative-director`, or ask "make me a reel about …".

**Important: the CD directs, it doesn't render.** It hands the work to your other video skills, such as a Remotion or HyperFrames editor, an ffmpeg-based reel editor, a storyboard skill or an AI video generator. **Those aren't included here.** Edit `references/roster.md` and `references/lanes.md` to list the skills you actually have. The CD also scans your installed skills each session and offers to add new ones.

The CD replies in a terse "caveman" style to save tokens. Briefs and scripts are written normally.

## License

MIT, see [LICENSE](LICENSE).
