---
name: silent-slice-of-life-style
description: "Directs and builds narration-free slice-of-life shorts in code: a faceless solid-white figure acts out one everyday choice and its consequence in a cool night-city or warm interior mood, told through full-body action, semantic animated captions (max two lines, keyword colour), big readable time/state cards, Foley, ambience and music. Covers performance direction (whole-body poses, reachable contacts, weight, walking with planted feet), a single cue timeline shared by picture, captions and sound, and native 9:16 and 16:9 composition. Use when the user asks for a \"silent short\", \"no-voiceover story video\", \"relatable daily-life animation\", \"phone habit short\", \"life lesson without narration\", \"aesthetic captions story\", \"small choices short\" or \"wordless story with text on screen\"."
---

# Slice-of-Life Silent Shorts

A 12-40 second story about a small daily decision, told without narration. The viewer understands it from the body: what the figure wants, what it costs, what they choose. Captions add the inner voice in a few words. Sound makes the room real. Nothing is decoration.

## When to use

- Habits, attention, procrastination, missed moments, small kindnesses, growth, routines.
- Vertical Shorts/Reels first; landscape versions composed natively when asked.
- Creators who do not want to narrate, or who publish in several languages (captions translate; picture stays).

## When not to use

- Explainers that need narration and diagrams: `stickman-minimal-style` or `whiteboard-sketch-style`.
- Game-like choice stories with UI: `pixel-art-theater-style`.
- Dark mysteries on a TV screen: `retro-crt-tv-style`.
- Generated (model) footage of cozy rooms: `ai-video-model-styles` (Cozy Storytelling look).

## Inputs

Ask once: the situation and the choice (one sentence), mood (night / warm), ratio(s), length (default 16 s), caption language(s), and whether narration is wanted (default none; if yes, route to `voiceover-direction`). Reuse `brief.md`.

## Workflow

1. **Story line.** Write the chain: want -> action -> cost (repeated with escalation) -> moment of choice -> new action -> small payoff. One character, one main space, at most 3 props. **Gate:** one-paragraph story + caption list.
2. **Cue timeline.** Fill `templates/cue-timeline.json`: every action with prepare / contact / result / settle times, captions (max two lines each), time cards, SFX and music marks, all derived from the same cue ids. Run `python3 scripts/cue_timeline_check.py templates/cue-timeline.json`. **Gate:** timeline table.
3. **Pose board.** Key poses drawn full-body at the final scale: sit, reach, place, slump, lie/stand, plus contact close-ups. Check reachability (no stretched limbs) and supports (seat, floor, mattress).
4. **Sample (the full short if 16 s, else the first 12-16 s).** Copy `templates/scene.html` to `scenes/sol/scene.html`, replace layout `L`, `CUES`, `CAPS`, `EVENTS`, and the `perform()` function. Render in the chosen mood and ratio(s). **Gate:** sample MP4, one question: "Does the story read without sound, and does the mood fit?"
5. **Sound.** Spot Foley at the contact times from `window.__scene.events`, add ambience and a music arc (establish, build, drop at the choice, resolve). Hand to `sound-design-mix`.
6. **Deliver and review.** `video-assembly-render`, then `video-quality-review` with the checklist below.

## Style bible

### Two moods (same drawing language, not a filter)

| | Night (cool) | Warm interior |
| --- | --- | --- |
| Wall / ground | `#101b30`, bands `#16264a`, floor `#0a1220` | `#c99d72`, bands `#d6ad83`, floor `#7d5034` |
| Furniture | frame `#1f2f50`, sheet `#2b3f68`, pillow `#3d5684` | frame `#6b3f2a`, sheet `#f1e0c3`, blanket `#c8664a` |
| Figure | `#eaf4ff`, glow `rgba(120,215,255,0.55)` blur 34 | `#fffaf2`, glow `rgba(255,214,150,0.45)`, thin edge `rgba(110,60,25,0.45)` |
| Accent (keyword, progress) | `#7fe3ff` | `#ffb54a` |
| Window | dark sky, moon `#d6e6ff` | contrast sky `#27325a`, moon `#f6efd8` |
| Ending dim | `rgba(4,8,20,0.45)` | `rgba(40,20,10,0.42)` |

Background detail stays low contrast (wallpaper bands at 35 percent, floor joints at 18 percent) so the figure is always the brightest shape. Endings dim the room, never the figure, and never fade to black.

### The figure

- Solid white, faceless, rounded: head radius 50, torso capsule width 64, limbs 32-42 wide with round caps (at 1080 short side scale 1.0; portrait scale 1.25).
- Fixed bone lengths: torso 150, upper arm 88, forearm 82, thigh 108, shin 104.
- Compose the whole silhouette in an offscreen layer first, then apply one glow pass, so joints have no seams.
- Emotion comes from posture: slump (torso +0.2 rad, head +0.2), recoil, hesitation (hand stops 0.3 s before contact), relief (shoulders and head rise).

### Performance rules

- Every action: prepare -> reach/contact -> result -> settle. Contacts are reachable: move the body closer instead of stretching the arm.
- Objects follow the hand only between grip and release; after release they rest on a support. Phones go screen-down with an unlit back.
- Sitting has a seat under the hip and feet on the floor (seat height about one shin length). Lying down: torso swings back to the pillow while legs rise onto the bed in 1.2-1.5 s.
- Walking: alternate support feet planted in world space, continuous root speed, heel-to-toe roll, start and stop with weight shifts. No foot sliding.
- Principal inactivity never above 2.5 s, except a deliberate hold with a reason (reading the ending, a heavy pause after the cost).

### Camera

Locked wide by default. One limited push (6-10 percent over 1.2-1.5 s) toward the decision contact, then ease back for the payoff. Contact inserts allowed as cuts. No continuous drift.

### Captions (the inner voice)

- Max two lines, 5-9 words total, bold sans (DejaVu Sans / Inter 800) 72 px (9:16) / 60 px (16:9), white with 12 px dark stroke; one or two keywords in the accent colour with soft glow.
- Entry: 0.28 s fade + scale 0.9 -> 1 with a slight overshoot; keyword pulses once (8 percent) after entry; exit 0.3 s fade.
- Reading time: at least 0.35 s per word, minimum 1.6 s per card. Place in the lower safe area (9:16 baseline about y 1720; 16:9 about y 1010) away from contacts.
- When captions are burned in from `cc.srt` (for example by `tools/make_demo.py`), load the scene with `?captions=0`, put the same lines in the SRT (max 24 characters per line in 9:16), and keep the picture's action above y 1480 (9:16) / 900 (16:9).

### Time and state cards

When waiting, money, battery or time drives the story, show a big card: 110 px numerals with units ("1:14 AM"), a progress bar, and agreeing evidence in the scene (clock hands, light change). Card in the upper area; never covers the figure or the contact.

### Sound (no narration does not mean silence)

In scene `events`, use library names (`tick` for steps and taps, `click`, `paper`, `pop`, `thud`, `chime`, `whoosh`, `swell`, `riser`, `sub-drop`) with `gain_db`; `gain` is linear. Room tone/ambience (-30 to -32 dB), Foley on every contact (phone tap, cloth rustle, switch click, mattress creak), a music bed (soft keys or guitar, -22 dB) with an arc: in at 0 s, simplifies during the cost, drops to one note at the choice, resolves on the payoff. Loudness -14 LUFS integrated.

## Variations

1. **Night City (cool):** the default night mood; good for phones, insomnia, late work.
2. **Warm Interior:** the warm mood; family, cooking, reading, small wins.
3. **Rainy Commute:** exterior night street, wet ground reflections, umbrella prop, cool cyan + sodium orange `#ff9d4a` streetlights.
4. **Morning Light:** pale walls `#efe6d8`, sunlight beam `rgba(255,236,190,0.35)`, accent `#ff8a5b`; new-habit and growth stories.
5. **Office Late:** desk, monitor glow `#9ad1ff`, accent `#ffd166`; overwork and boundary stories.

## Quality checklist

- [ ] With sound off and captions hidden, the story still reads (want, cost, choice, payoff).
- [ ] `cue_timeline_check.py` passes: captions max two lines and readable; actions have prepare/contact/result; SFX share cue times.
- [ ] Contacts visible in the encoded video: hand reaches the object, object moves only while held, rests after release.
- [ ] Seated and lying poses supported; walking feet planted; bone lengths constant.
- [ ] Time/state cards large and agreeing with the scene.
- [ ] Ending keeps the figure readable (no black tail); final caption readable at least 2 s.
- [ ] Each delivered ratio composed natively (no crop); safe areas respected.
- [ ] Ambience, Foley and music present and balanced; master at -14 LUFS.

## Common mistakes

- A breathing idle loop pretending to be acting.
- Captions that narrate what the picture already shows ("she puts the phone down").
- Camera drift to create "energy".
- Stretching an arm to a target out of reach instead of leaning in.
- Applying a warm colour filter over the night version and calling it the warm mood.

## Troubleshooting

- **Figure looks like it stands in front of the bed:** the seat is too high; lower the mattress so floor-to-hip is about one shin length plus 20 units.
- **Figure turns grey at the end:** the dim layer is drawn after the figure; draw it right after the room.
- **Glow seams at joints:** compose the silhouette offscreen, glow once.
- **Caption pulse looks jittery:** pulse only keywords, once, within 0.35 s.
- **Repetition reads as one day:** a week of the same action needs three changes at once: a counter card (DAY 2 -> 7), a window cycling day/night, and a state that worsens each pass (leaves droop, colour fades). Make each pass faster than the last.
- **The turn feels unmotivated:** give it a physical trigger in front of the figure (a leaf falls into the walking path), let the head follow it down, then a 0.4 s hesitation before the new action.

## Works with

- `story-architecture` (story line), `storyboard-shot-planning` (shots), `walk-cycle-character-motion` and `character-design-consistency` (performance).
- `deterministic-canvas-engine` (render), `sound-design-mix` (Foley and music), `video-assembly-render`, `video-quality-review`, `youtube-publishing-kit`.
- `kinetic-typography-style` for type-heavy alternatives; `voiceover-direction` only if narration is requested.

### Demo

`examples/demo/` holds a 34 s wordless film in native 9:16, *The plant that waited* (warm mood): a faceless figure walks past a drooping plant with a glowing phone, a week passes (DAY counter, day/night window, three quicker passes), a leaf falls into their path, the phone goes face down, two hands lift the can and water the soil, and the next morning a new leaf unfolds. The story captions it uses live in `cc.srt` (burned in), the time cards are drawn in the scene. Files: `demo.html`, `cc.srt`, `demo.json`, `demo-9x16.mp4`, `preview.gif`, `poster.jpg`. Rebuild from the library root:

```bash
python3 tools/make_demo.py silent-slice-of-life-style --aspect 9:16 --workers 2
```

References: `references/performance-direction.md`. Templates: `templates/scene.html`, `templates/cue-timeline.json`. Example: `examples/watering-the-plant.md`.
