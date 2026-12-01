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
<a href="#quick-start">Quick start</a> ·
<a href="docs/styles.html">Style atlas</a> ·
<a href="CHANGELOG.md">Changelog</a> ·
<a href="https://github.com/wangshuosss34/vibe-knowledge-director/releases">Releases</a>
</p>

</div>

![sample](docs/hero.jpg)

> A 25-second real sample, *The Shape of Forgetting*: black-gold chronicle, scenes cut on downbeats, Foley only when a number lands. The default export contains sound effects only; add platform music when publishing. Source: [`examples/blackgold-demo/`](examples/blackgold-demo/).

> **First time here?** Jump to [Quick start](#quick-start): install the skill once, then give the agent one brief. It creates the project, sets the beat grid and renders the film.

## What it is

Give it a knowledge topic; it returns a Chinese knowledge short ready to publish:

| You provide | It does |
|---|---|
| **Topic + one-line brief** | Researches 3–6 facts into `notes/sources.md`, graded A/B/C |
| **Style** (or "you decide") | Picks one of 47 specs and rebuilds the world, props and three drops for the topic |
| **Duration + aspect ratio** (optional) | Defaults to 150s 16:9 horizontal; specify any duration, or a 15–30s vertical derivative |
| **BGM** (optional) | Analyzes BPM / beats / drops for storyboard timing; never mixed into the default export |

**Minimum input:** topic and style. Aspect defaults to 16:9 horizontal (1920×1080), duration to 150s, and BGM to a silent beat grid; anything you specify overrides the default.

**Recommended durations are not hard limits.** You can specify 120s horizontal or 24s vertical; outside the recommended ranges, scene count and subtitle density must be re-planned.

The workflow, docs and subtitles are Chinese-first by design. The Remotion engine and CLI are language-agnostic, but this skill is built for Chinese knowledge videos.

## Quick start

Once the skill is installed, every episode starts with **one brief**; check the environment on first use. The agent creates the project, analyzes the BGM, researches, writes the storyboard and renders; you only approve the storyboard.

| Who | What |
|---|---|
| You | Install the skill, check the environment, give one brief, approve the storyboard |
| Agent | Create the project, set the beat grid, research, treatment, storyboard, scenes, build / preview / render / QC |

Two things that look like user steps but are not:

| Looks like | Actually |
|---|---|
| Create a project | Copies a working directory for this episode (template + styles + tools + outputs); it is not a second install |
| Set the beat grid | Produces `analysis/beats.json`; with a track it analyzes BPM / beats / drops, without one it writes a silent grid. Neither mixes BGM into the final cut |

This repo is an agent skill: a playbook, a Remotion template and a set of scripts. "Installing" simply means putting the repo where your agent can read skills; the agent then follows `SKILL.md` and calls the scripts.

### 1. Install the skill (once)

Clone the repo into your agent's skills directory:

**Qoder**

```bash
mkdir -p ~/.qoder/skills
git clone https://github.com/wangshuosss34/vibe-knowledge-director.git \
  ~/.qoder/skills/vibe-knowledge-director
```

**Claude Code**

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/wangshuosss34/vibe-knowledge-director.git \
  ~/.claude/skills/vibe-knowledge-director
```

**Codex**

```bash
mkdir -p ~/.codex/skills
git clone https://github.com/wangshuosss34/vibe-knowledge-director.git \
  ~/.codex/skills/vibe-knowledge-director
```

Project-level install: use `.qoder/skills/`, `.claude/skills/` or `.agents/skills/` under your project root. Restart the session afterwards.

Qoder and Codex also support `.agents/skills/`; if those two should share one copy, install to `~/.agents/skills/vibe-knowledge-director`. Claude Code still uses `~/.claude/skills/`.

> Windows: run these in Git Bash (`mkdir -p` and the line continuation are bash syntax, not PowerShell). If you already cloned the repo, move it to that path instead of cloning again.

### 2. Check the environment

| Tool | Version | Used for |
|---|---|---|
| Git | Any recent version | Cloning the repo |
| Node.js | 18+ (20+ recommended) | Remotion and npm dependencies |
| Python | 3.10+ | Project setup, BGM analysis, timeline build |
| ffmpeg | Any recent version | MP4 encoding; if missing, install ffmpeg or `pip install imageio-ffmpeg` |
| Chrome / Edge | Any recent version | Fallback for previews and renders; an installed Remotion Headless Shell is preferred, so no extra Chromium download is required |

Remotion is free for individuals and companies of up to 3 people; read the [Remotion license](https://www.remotion.dev/license) for larger commercial use.

If `python` points to Python 2 or 3.9, use `python3` or your 3.10+ interpreter in the commands below.

### 3. Give the agent one brief

Open Qoder / Claude Code / Codex in any working directory (the agent must be able to run terminal commands), then say:

> Use vibe-knowledge-director to make a knowledge video about the Ebbinghaus forgetting curve: black-gold chronicle, 16:9 horizontal, 2 min 30 s; no BGM, use a silent grid.

Or fill in the fields:

```text
Make a [2 min 30 s] [16:9 horizontal] knowledge video with Remotion.
Topic: [point + one-line explanation]
Style: [style name, or "you decide"]
Duration: [2 min 30 s / 16 s]
Aspect: [16:9 horizontal / 9:16 vertical]
BGM: [file path or track name; write "none" if absent]
```

The agent then does the rest:

1. Creates this episode's project directory: copies the Remotion template, 47 styles and tools, and runs `npm ci` from the bundled lockfile (about 350 MB once; later projects hit the local npm cache and usually finish in 10–30 seconds).
2. Sets the beat grid: analyzes BPM / beats / drops if you provided a track, otherwise writes a silent grid.
3. Researches 3–6 facts into `notes/sources.md` and writes the treatment to `notes/treatment.md`.
4. Writes `storyboard.json` and builds the reviewable `storyboard.md` from its compiled timeline.
5. **Pauses and asks you to approve the treatment and timeline.**
6. After approval: scenes, build, preview, render, QC.

You do not need to run `new_project.py`, `prepare_bgm.py`, build or render yourself. Subtitle length, beat anchors, Foley and silent-export rules live in [`SKILL.md`](SKILL.md) and do not need repeating. It only asks about topic and style, and only when they are missing: each question gives four concrete choices (the tool's per-question maximum) plus the built-in "Other" — five in total — with no duplicate custom option. Aspect, duration and BGM are not asked separately — the defaults are 16:9 horizontal, 150s and a silent grid, and your explicit choice overrides them. Topic and style defaults are used only when you say "you decide", "just do it" or "don't ask". For style it offers four choices — black-gold recommended plus three for the topic — and never dumps the 47-style table. The agent restates your choices before starting and pauses once after the storyboard.

BGM only affects beat analysis and is not mixed into the final cut by default. If you want the track in the final video, say "include this song in the final video". See "BGM handling" below for the three modes.

Trigger phrases: "make a knowledge video about X", "Vibe Knowledge Awards", "beat-synced knowledge short".

### 4. Approve the storyboard, get the film

You can supply a script or storyboard and keep your specified shot order, captions and timing. The agent fills in open production details. If a handwritten `storyboard.md` already exists, the compiled review is saved as `out/storyboard.timeline.md`.

The agent pauses once after the storyboard and shows you the treatment, timeline and preview frames. After you approve, it renders and delivers:

```text
<episode project>/out/final.mp4          final cut
<episode project>/out/contact_sheet.jpg  contact sheet
<episode project>/out/qc.txt             automated checks
<episode project>/storyboard.md          scene direction, captions, timing and sound cues
```

To revise, just say "make the number in scene 3 bigger", "subtitles are too dense" or "switch to glassmorphism"; the agent edits `storyboard.json` or `src/scenes/` and rebuilds. The storyboard approval is the only mandatory stop; say "just do it" to skip it.

## Manual mode (optional)

Only needed if you want to control each step yourself or debug the scripts; the agent does not require you to run these.

### Create a project

```bash
# adjust the path: Claude Code uses .claude, Codex uses .codex;
# shared install uses ~/.agents/skills/...; project-level uses .qoder/skills/... or .agents/skills/...
python ~/.qoder/skills/vibe-knowledge-director/scripts/new_project.py \
  ./my-film --style blackgold-chronicle --venv
cd my-film
```

This is not a second install; it copies a separate working directory for this episode:

- copies the Remotion template, all 47 styles and the tools into `./my-film`;
- applies the theme from `--style` (black-gold chronicle here);
- creates a `.venv` if Python packages are missing;
- runs `npm ci` from the bundled lockfile (about 350 MB once; later projects reuse the local npm cache and usually take 10–30 seconds).

`./my-film` is your film project. Run the remaining commands inside it.

> The setup prints a `PY=...` line. If a later command raises `ModuleNotFoundError`, use that path instead of `python`, or activate the project venv (`source .venv/Scripts/activate` on Windows Git Bash, `source .venv/bin/activate` on macOS / Linux).
>
> Slow npm: `npm config set registry https://registry.npmmirror.com` and retry.
>
> If the first Chrome download stalls, set `REMOTION_BROWSER_EXECUTABLE` to an installed browser or reuse another Remotion project’s browser cache.

### Set the beat grid

This is not a check for whether you supplied a BGM; it produces this episode's beat map, `analysis/beats.json`, which the storyboard uses to align scene cuts and key actions.

```bash
# with a reference track: put the file in the project root (or use an absolute path); analyze beats only
python tools/prepare_bgm.py my-track.mp3 --target 150

# without a track: 150-second silent grid
python tools/silence.py --seconds 150 --bpm 90
```

`150` is the example duration (2:30). Use `120` for 2:00 or `180` for 3:00. Both paths write `analysis/beats.json`; with a reference track you also get a beat map at `analysis/bgm_map.png`.

### Build and render manually

```bash
python tools/build.py              # storyboard.json → frame timeline + mix.wav
python tools/preview.py --scenes   # preview sheets
python tools/preview.py 340 352 676  # specific frames
python tools/render.py             # → out/final.mp4 (add --debug only if needed)
python tools/qc.py                 # → out/qc.txt + out/contact_sheet.jpg
python tools/qc_sfx.py             # Foley density check
```

Where to change things:

- Copy / timing → `storyboard.json`, then `build.py`
- Visuals → `src/scenes/`
- Levels → `gain` / `meta.sfxGain`
- Style → `python tools/apply_style.py --list`, then e.g. `python tools/apply_style.py 玻璃拟态`

## BGM handling

A reference BGM is a metronome, not background music. The three modes change only the final audio track; the storyboard timeline always comes from the same `analysis/beats.json`:

| Mode | Use when | How | Final audio |
|---|---|---|---|
| Silent grid | No music file | `python tools/silence.py --seconds 150 --bpm 90` | SFX only |
| Reference BGM (default) | You have a track and only want its beats | `python tools/prepare_bgm.py my-track.mp3 --target 150` | SFX only; **BGM not mixed in** |
| Export with BGM | The mp4 itself must contain the track | Run `prepare_bgm.py ... --target 150`, then `build.py --with-bgm` or set `meta.bgmExport="include"` | BGM + SFX |

**The default is "reference BGM", not "export with BGM".** Running `prepare_bgm.py` alone does not put the track into the mp4; to include it you must also pass `--with-bgm` or set `"bgmExport": "include"`. `build.py --no-bgm` forces a silent export.

**The default BGM excerpt is continuous.** Use `--start` to select the source offset and `--target` to set the length. If the source is too short, adjust the offset, choose a shorter duration, or use another track. When truncating from 0 cuts off a large part of the track, the script suggests `--start`; if the excerpt does not start at 0, trim the same lead-in from the platform track before aligning. Opt in to `--mode splice` when you intend to keep the edited soundtrack. If you add the platform track later, use the same version and verify two separated cues.

**Add platform music when publishing:** the silent export keeps SFX only and raises them by 4 dB to leave masking room. Pick a track from the Douyin/Jianying library and align its first drop to the anchor times in `notes/publish.md` (add `--debug` only if you need frame-level alignment); if the platform music buries the SFX, raise `meta.sfxGain` by 2–4 and re-export.

**When exporting with BGM:** the BGM is normalized to −19.5 dBFS and ducked by 3 dB on heavy hits (`meta.autoDuck`); listen to the mix yourself, the model cannot hear it. Reference tracks stay local and are never distributed with the repo.

## What you get

All paths are inside this episode's project directory:

```
out/final.mp4            final cut (h264 + aac; SFX only by default)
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

## License and upstream

Code and docs are MIT. Foley is CC0 (Kenney). Fonts are OFL (Noto Serif SC / Lora). No commercial music is included; user-provided BGM is analyzed locally and is not mixed into the default export. Upstream attribution and asset boundaries are in [`NOTICE.md`](NOTICE.md) and [`docs/SOURCE_AUDIT.md`](docs/SOURCE_AUDIT.md).

---

<div align="center">

If this saves you an episode's worth of work, a <a href="https://github.com/wangshuosss34/vibe-knowledge-director">star</a> helps. Issues for new styles or formats are welcome.

</div>