# Example: "The plant that waited" (20 s, 9:16, warm mood)

## User request

> A silent short, warm cozy room, about someone who keeps forgetting to water their plant until they finally make it a habit. Vertical, English captions, no voice.

## Story line (gate 1)

Want: a healthy plant. Action: the figure walks past the drooping plant, phone in hand. Cost: days pass, leaves droop further. Choice: they stop, set the phone down, fill the watering can, water. Payoff: a new leaf the next morning, the figure smiles by posture (shoulders up, head tilt).

Captions:
1. "Later." (keyword: Later.)
2. "Later turned into / a whole week." (keyword: week.)
3. "Not later. / Now." (keyword: Now.)
4. "Small things / grow back." (keyword: grow)

## Cue timeline (gate 2, excerpt of templates/cue-timeline.json)

| id | prepare | contact | result | settle | visible |
| --- | --- | --- | --- | --- | --- |
| walk-past | 0.0 | 0.4 | 2.6 | 2.9 | Walks left to right, planted feet, glances at plant 1.6 s |
| days | 3.0 | 3.0 | 7.0 | 7.4 | Time card DAY 1 -> DAY 7, window light cycles 3 times, leaves droop in 3 states |
| stop-turn | 7.6 | 8.0 | 8.6 | 8.9 | Stops mid-walk, turns toward plant (weight shift) |
| phone-down | 9.0 | 9.5 | 9.7 | 10.0 | Phone placed screen-down on the shelf |
| water | 10.4 | 11.2 | 13.4 | 13.8 | Lifts can (both hands), tilts, water stream reaches soil, sets can down |
| new-leaf | 15.0 | 15.6 | 16.6 | 17.0 | Time card NEXT MORNING; a new leaf unfolds; figure leans in |

`python3 scripts/cue_timeline_check.py scenes/sol/cue-timeline.json` -> PASS.

## Composition (9:16)

- Plant on a shelf at x 760, y 1200; walking path along floor y 1500; window upper-left with morning light in the last beat (Morning Light variation for the payoff only, if approved).
- Time card upper area y 330; captions baseline y 1720, max two lines at 72 px.

## Sound plan

Soft room tone (-32 dB), footsteps on wood at every planted step, phone tap 9.5 s, can lift clink 10.8 s, water pour 11.2-13.4 s, can set down 13.6 s, small chime as the leaf opens 15.6 s. Music: acoustic guitar, simplifies during the days, drops to one note at 8.0 s, resolves at 15.0 s.

## Sample gate question

"Here is the full 20-second render. Does the story read without sound, and does the warm mood fit?"
