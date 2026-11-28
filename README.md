# Creative Director for Claude Code

The entry point of a video and motion design studio inside Claude Code. Tell it about the video, reel or animation you want. It will:

1. Scan your installed video and design skills, then pitch the **director style** that fits best, with a runner-up. Examples: creator reel, AI film, Apple-style launch, Vox-style explainer, archival editorial, procedural animation, data loop.
2. Show the **full gallery** of animations and graphics with pick codes, starred picks first. It includes 16 effect demos in `references/gallery-media/`.
3. Build an ideas list, then hand the brief to the chosen skill.
4. Stay on as the **reviewer** while the video gets built.

## Contents

```
skills/creative-director/
  SKILL.md
  references/  roster, lanes, animation-vocabulary, gallery (.md/.html + 16 mp4 demos), kaye-playbook
  tools/build_gallery.py   rebuilds gallery.html from gallery.md
```

## Install

```bash
git clone https://github.com/maxnguyen4work-hash/creative-director
cp -r creative-director/skills/creative-director ~/.claude/skills/
```

Then in Claude Code type `/creative-director`, or ask "make me a reel about …".

The roster refers to other skills by name, such as editorial-film-edit, storyboard and Remotion skills. The Creative Director routes only to the ones you have installed, so edit `references/roster.md` to match your setup.

## License

MIT, see [LICENSE](LICENSE).
