---
videomd: 1
name: jjj
description: 'A frustrated driver sits in slow traffic; The everyday traffic jam that motivates the whole video; He just lost his job at the building-supply store Made with (inferred): 3D render 100%'
source:
  file: JJJ.mp4
  sha256: e30b52e0dc973fc3d4999c651ddbb540a60d60364fc90df89eabdab30e8765d8
  duration: 178.17
  size: 360x640
  fps: 30.0
  aspect: '9:16'
shots: 68
scenes: 67
lang: en
made_mix:
  cg_3d: 1.0
confidence: 0.855
readers:
- tools
- agent
open_questions: 1
generator:
  name: rea-video
  version: 0.1.0
---

# JJJ.mp4

**Verdict** (inferred): Mixed production: 3D render 100%; overlays: animated sticker / GIF, styled text, text labels, static graphics, subtitles, title (composited in code / an editor); audio: voice + 169 possible sound effects (unconfirmed signal candidates); packaging: 17 subtitle lines, styled text ×9, text labels ×261, stickers / GIFs ×1, 146 possible sound effects at text / sticker pops (unconfirmed)
**Narrative**: #01-02 grab attention → #03 He just lost his… → #04 Place marker bef… → #05 Idea: put one ro… → #06 The elevated roa… → #07 Where the delay … → #08 Alarm / somethin… → #09 Time passing in … → #10 The junction kee… → #11 First naive solu… → #12 Material and foo… → #13 Concrete columns… → #14 The columns them… → #15 Near miss → #16 Cars keep hittin… → #17 Squeeze it from … → #18 Enough tension l… → #19 Anchor the tensi… → #20 Steel cables ins… → #21 Tension the cabl… → #22 Prestressed conc… → #23 But it needs sup… → #24 Falsework blocks… → #25 The scaffolding … → #26 No more scaffold… → #27 Span complete → #28 Beams cast off-s… → #29 Precast concrete → #30 Beam leaves the … → #31 Precast beams, n… → #32 Heat and cold mo… → #33 Column detail → #34 Car hits the col… → #35 Damage close-up → #36 Rubber plus stee… → #37 Bearing pad in d… → #38 Bearing pad, nam… → #39 Leave a gap at e… → #40 Expansion joint,… → #41 Why the joint ex… → #42 Joint takes the … → #43 Gap opens in the… → #44 Years later the … → #45 Car about to hit… → #46 Car hits the ste… → #47 Look under the a… → #48 Approach slab, n… → #49 Rain test → #50 Water pools → #51 Cut-away transit… → #52 Crown the deck, … → #53 Water goes down → #54 Outlet → #55 Storm drain, nam… → #56 Under the finish… → #57 No more ponding → #58 Markings → #59 Lines painted → #60 Barrier at the e… → #61 Inclined face → #62 Car is redirecte… → #63 Back in lane → #64 New Jersey barri… → #65 Paving → #66 Markings, lights… → #67 Ready → #68 call to action
**Made with** (inferred, by duration): 3D render 100%
**Remake**: 68 3D render shots → 25 generation units, 25 MiniMax H3 / H3 Max calls

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were picked off the mix…

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 5943 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/scenes.md | 1151 | Scenes: the parts of a long video · read first for a long video, then open the shots you need
video/content.md | 1077 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 50 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 1730 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 3532 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/packaging.md | 4336 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 27109 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 921 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 371513 | Full raw data · for programs; a model rarely needs it
shots/ | - | contact sheet, first and last frame of each shot · checking by eye
storyboard.jpg | - | storyboard of the whole video · the whole video at a glance
stems/ | - | voice, music and effects stems · listening, remaking the sound
sfx/ | - | a clip of each sound effect · finding matching effects
packaging/ | - | subtitle files, packaging timeline, sticker frames · remaking subtitles and packaging
audio.png | - | waveform and beat chart · seeing the rhythm
```

## How to read

- One shot per line: `#<n> start-end (s) | key value | …`. A key ending in `~` is the tools' inference; keys without it are visible on screen or measured directly.
- `story` job in the story and the point · `seen` what is on screen · `act` acting (emotion, strength, face) · `camera` camera move · `overlay` overlays · `made~` how it was made (inferred) · `material~` where the material came from (inferred) · `remake` remake route · `flag` needs a second look
- Full detail for a shot is in `video/shots/<n>.md` (e.g. `video/shots/07.md`).
- What is “seen” can be checked against the frames; what is “inferred” is the tools' and image readers' judgement, with the basis in each shot file. When they disagree, trust the frames.
