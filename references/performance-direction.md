# Performance direction for wordless shorts

## Write the action chain first

For each segment write: trigger -> prepare -> body/prop action or contact -> visible consequence -> reaction or choice -> return to rest. Only then place captions, camera and sound. If you delete the captions and the segment no longer makes sense, the acting is missing, not the text.

## Whole-body key poses

1. Design head, shoulders, torso, pelvis, knees and feet for each key pose before solving hands.
2. Targets must be reachable. If the hand cannot reach, move the hip, lean the torso (max about 0.5 rad seated) or take a step.
3. Hands start from a real rest (lap, hip side, table) and return there.
4. Weight travels through the body: lifting, pulling, standing up all involve shoulders, pelvis and the support leg.

## Contact protocol

| Phase | What must be visible | Typical time |
| --- | --- | --- |
| Approach | hand travels on an arc, slows near the object | 0.5-0.9 s |
| Contact | hand meets the object; SFX here | 1 frame |
| Use | object follows the hand transform | 0.3-2 s |
| Release | object rests on a support before the hand leaves | 0.1-0.2 s |
| Return | hand back to rest | 0.4-0.6 s |

Phones: screen-down shows the unlit back. Cables: show unplugged -> approach -> port engaged -> status change; never fade a cable in.

## Walking

- Mark real walking intervals and alternating support feet on the ground plane.
- Continuous root speed; ease only at start/stop or obstacles, never per step.
- Stance foot fixed in world coordinates (check with camera transform), swing foot clears the ground, heel strike, roll, toe-off around the toe.
- Knees absorb landing; pelvis moves over the support foot.
- Footstep Foley at the exact contact time and position.

## Sitting, standing, lying

- Sit: seat under the hip, feet on the floor, seat height about one shin length.
- Stand up: lean forward, hands push, weight moves over the feet, then extend.
- Lie down: torso rotates back onto the pillow (about -1.4 rad) while legs rise onto the mattress, 1.2-1.5 s; add blanket occlusion after.

## Rhythm

- Repetition must escalate (each scroll costs more: time card jumps further, posture slumps more).
- Pauses are for reading a result; give each pause a reason in the timeline.
- The choice moment gets the push-in and the music drop; the payoff gets space (2-3 s hold).

## Captions as inner voice

- Say what the picture cannot: intention, irony, the stake. "Just one more." works; "She scrolls." does not.
- One idea per card, max two lines, keyword colour on the word that carries the turn.

## Review record (per delivered file)

- Performance: each event with start/end, prepare, action, consequence, return, verdict at 1x.
- Locomotion: each walking segment checked for planted feet and continuity, or "not applicable" with a reason.
- Camera: each move with its motive and settle time.
- Captions: measured bounds at phone size, entry and stable reading interval.
- Time passage: card readable, units present, scene evidence agrees.

## Recipes proven in the demo film (`examples/demo/demo.html`)

- **Standing walk with the template figure.** Hip at `floorY - 0.98 x (thigh + shin) x s` so knees keep a slight bend; feet from a `walk()` that plants the stance foot in world space (stride = root travel per cycle / 2) and lifts the swing foot about 34 px; hip bob 10 px. Footstep `tick` events come from the same cycle times.
- **Phone-in-hand pass.** Head tilted down (+0.42 rad), near hand at chest height holding the lit phone, far arm swinging. The phone's soft light is the only colour on the white figure, so the habit reads in one frame.
- **Two-hand lift.** Both hands go to the handle points of the object (near hand first, far hand 0.3 s later), the object then follows the midpoint of the hands; tilt it only after the lift settles; set it down on the same spot it came from, then release one hand at a time.
- **Payoff without a face.** Shoulders rise (move the shoulder point up the torso), then the torso leans toward the result and the head tilts; hold 3 s.
