<div align="center">

<h1>Vibe Knowledge Director</h1>

<p><strong>Turn one knowledge topic into a publishable Chinese knowledge short.</strong></p>

<p>47 visual styles · BGM-locked storyboard · optional Foley · burned-in Chinese subtitles · 16:9 primary + 9:16 derivative · Remotion</p>

<p>
<a href="CHANGELOG.md"><img src="https://img.shields.io/badge/version-1.1.0-d4af37.svg" alt="version"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111.svg" alt="license"></a>
<a href="https://www.remotion.dev/"><img src="https://img.shields.io/badge/Remotion-4.0.533-0b84ff.svg" alt="Remotion"></a>
<a href="https://nodejs.org/"><img src="https://img.shields.io/badge/node-%E2%89%A518-339933.svg" alt="Node"></a>
<a href="docs/styles.html"><img src="https://img.shields.io/badge/styles-47-d4af37.svg" alt="styles"></a>
</p>

<p>
<a href="README.md">中文</a> ·
<a href="docs/styles.html">Style atlas</a> ·
<a href="CHANGELOG.md">Changelog</a> ·
<a href="https://github.com/wangshuosss34/vibe-knowledge-director/releases">Releases</a>
</p>

</div>

![sample](docs/hero.jpg)

> A 25-second real sample, *The Shape of Forgetting*: black-gold chronicle, scenes cut on downbeats, Foley only when a number lands. The default export contains sound effects only; add platform music when publishing. Source: [`examples/blackgold-demo/`](examples/blackgold-demo/).

## What it is

Give it a knowledge topic; it returns a Chinese knowledge short ready to publish:

| You provide | It does |
|---|---|
| **Topic + one-line brief** | Researches 3–6 facts into `notes/sources.md`, graded A/B/C |
| **Style** (or "you decide") | Picks one of 47 specs and rebuilds the world, props and three drops for the topic |
| **Duration + aspect ratio** | Recommended 2–3 min (120–180s) horizontal primary; 15–30s vertical derivative; any duration can be specified |
| **BGM** (optional) | Analyzes BPM / beats / drops for storyboard timing; never mixed into the default export |

**Minimum input:** topic, style, duration and aspect ratio. BGM is optional; without it the tool uses a silent beat grid.

**Recommended durations are not hard limits.** You can specify 120s horizontal or 24s vertical; outside the recommended ranges, scene count and subtitle density must be re-planned.

The workflow, docs and subtitles are Chinese-first by design. The Remotion engine and CLI are language-agnostic, but this skill is built for Chinese knowledge videos.

## Quick start

```bash
# 1. Create a project (first run installs ~600 MB of npm dependencies)
python <skill>/scripts/new_project.py ./my-film --style blackgold-chronicle --venv
cd my-film

# 2. Timing (choose one)
python tools/prepare_bgm.py my-track.mp3 --target 120   # reference track: analyze beats only
python tools/silence.py --seconds 120 --bpm 90          # no track: silent grid

# 3. Storyboard → build → preview → render
python tools/build.py
python tools/preview.py --scenes
python tools/render.py
```

Then ask Qoder / Claude Code / Codex:

> Make a knowledge video about the Ebbinghaus forgetting curve, black-gold chronicle style, 2 minutes, 16:9.

The agent follows [`SKILL.md`](SKILL.md): clarify, research, treatment, storyboard, scenes, preview, render, QC. **It pauses after the storyboard** and asks you to approve the treatment and timeline before writing scenes.

## What you get

```
out/final.mp4            final cut (h264 + aac; SFX only by default)
out/debug.mp4            half-size debug cut with frame numbers and beats
out/contact_sheet.jpg    contact sheet
out/qc.txt               automated checks
out/sfx_report.txt       Foley density report
notes/sources.md         fact → source → A/B/C grade
notes/treatment.md       creative treatment
storyboard.json          single source of truth
storyboard.md            human-readable timeline
notes/publish.md         titles / description / tags / cover frame
```

## Styles

47 style specs: 44 upstream + the `blackgold-chronicle` house style + `morph` / `render3d`. The 12 Jianying trends are aliases over existing specs, not 12 new skins.

Only `blackgold-chronicle` ships an executable `overrides/` theme today. The other 46 are design specs to implement with the template components. This is not "47 one-click templates".

Browse all styles: [docs/styles.html](docs/styles.html) · [Markdown version](docs/styles.md).

## Install

**Qoder / Claude Code**

```bash
git clone https://github.com/wangshuosss34/vibe-knowledge-director.git ~/.qoder/skills/vibe-knowledge-director
# or project-level: .qoder/skills/vibe-knowledge-director/
```

**Codex:** copy to `~/.codex/skills/vibe-knowledge-director/` (or `.agents/skills/` in a project). Restart the session after installing.

## Requirements

- Node.js 18+ (20+ recommended)
- Python 3.10+
- ffmpeg (or `imageio-ffmpeg`, bundled by the scripts)
- Chrome / Edge for rendering (avoids downloading Chromium)

Remotion is free for individuals and companies of up to 3 people; read the [Remotion license](https://www.remotion.dev/license) for larger commercial use.

## License and upstream

Code and docs are MIT. Foley is CC0 (Kenney). Fonts are OFL (Noto Serif SC / Lora). No commercial music is included; user-provided BGM is analyzed locally and is not mixed into the default export. Upstream attribution and asset boundaries are in [`NOTICE.md`](NOTICE.md) and [`docs/SOURCE_AUDIT.md`](docs/SOURCE_AUDIT.md).

---

<div align="center">

If this saves you an episode's worth of work, a <a href="https://github.com/wangshuosss34/vibe-knowledge-director">star</a> helps. Issues for new styles or formats are welcome.

</div>