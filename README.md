# Slice-of-Life Silent Shorts

> Narration-free figures acting out everyday choices with captions, Foley and music.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Stickman and character styles). Version 1.3.1.

Directs and builds narration-free slice-of-life shorts in code: a faceless solid-white figure acts out one everyday choice and its consequence in a cool night-city or warm interior mood, told through full-body action, semantic animated captions (max two lines, keyword colour), big readable time/state cards, Foley, ambience and music. Covers performance direction (whole-body poses, reachable contacts, weight, walking with planted feet), a single cue timeline shared by picture, captions and sound, and native 9:16 and 16:9 composition. Use when the user asks for a "silent short", "no-voiceover story video", "relatable daily-life animation", "phone habit short", "life lesson without narration", "aesthetic captions story", "small choices short" or "wordless story with text on screen".

## Demo film

[![The plant that waited](examples/demo/preview.gif)](examples/demo/demo-9x16.mp4)

**The plant that waited**: A wordless 9:16 short: a faceless figure walks past a drooping plant for a week, phone in hand, until a falling leaf stops them.
34 s · 9:16 · no narration, the script is shown as captions (CC) · [watch the full film](examples/demo/demo-9x16.mp4) · [captions file](examples/demo/cc.srt) · [poster](examples/demo/poster.jpg)

The film is rendered entirely from code by this skill ([`demo.html`](examples/demo/demo.html)). Rebuild it from the
central repository with `python3 tools/make_demo.py silent-slice-of-life-style` --aspect 9:16.

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/silent-slice-of-life-style.git ~/.claude/skills/silent-slice-of-life-style
```

Project-only install: clone into `<your-project>/.claude/skills/silent-slice-of-life-style` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `silent-slice-of-life-style` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the silent-slice-of-life-style skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  watering-the-plant.md
  demo/
    cc.srt
    demo-9x16.mp4
    demo.html
    demo.json
    poster.jpg
    preview.gif
    readcheck.json
references/
  performance-direction.md
scripts/
  cue_timeline_check.py
templates/
  cue-timeline.json
  scene.html
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Original skill. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).
