<div align="center">

<h1>Vibe Knowledge Director</h1>

<p>Turn a topic into a Remotion explainer with a storyboard, Chinese subtitles, and visuals timed to music.</p>

<p><strong>1920×1080 landscape · 30 fps · 2 min 30 sec · no narration by default</strong></p>

<p>
<a href="#quick-start">Quick start</a> ·
<a href="#sample">Sample</a> ·
<a href="#deliverables">Deliverables</a> ·
<a href="docs/styles.md">Style catalog</a> ·
<a href="README.md">简体中文</a>
</p>

</div>

## Quick start

### 1. Install the skill

For Codex, run this command, then open a new agent session.

```bash
git clone https://github.com/wangshuosss34/vibe-knowledge-director.git "$HOME/.agents/skills/vibe-knowledge-director"
```

| Agent | Install directory |
|---|---|
| Codex | `~/.agents/skills/vibe-knowledge-director` |
| Claude Code | `~/.claude/skills/vibe-knowledge-director` |
| Qoder | `~/.qoder/skills/vibe-knowledge-director` |

Replace the destination for Claude Code or Qoder. The command works in Bash and PowerShell. You need Git, Node.js 18+ (20+ recommended), and Python 3.10+. The agent installs npm dependencies for the episode project. Rendering prefers an installed Remotion Headless Shell and can use local Chrome or Edge.

### 2. Give the agent a topic and a style

> Use `vibe-knowledge-director` to make a video about why coffee never heats itself back up. Pick the style for me.

You can also specify a duration, aspect ratio, or music file. If you supply a script or storyboard, the agent follows your specified subtitles, shot order, and timing, then fills in the remaining visuals and sound cues.

### 3. Approve the storyboard and get the film

The agent researches the facts, drafts the script, and shows you the creative treatment and `storyboard.md`. Approve the storyboard to continue with scene implementation, previews, rendering, and quality checks. You can request a short preview of the opening or the hardest scene. If the plan is settled, say “go straight to production” to skip storyboard approval.

## Sample

![The Shape of Forgetting in the black-and-gold chronicle style](docs/hero.jpg)

*The Shape of Forgetting* is an approximately 25-second sample showing animated figures, cuts, and subtitle placement. [Animated preview](docs/demo.gif) · [Landscape source](examples/blackgold-demo/) · [Portrait source](examples/blackgold-vertical/)

## Format and music

| Format | Resolution and frame rate | Duration |
|---|---|---|
| **Landscape** (default) | **1920×1080, 16:9, 30 fps** | 2 min 30 sec by default. Recommended range of 2–3 min |
| Portrait cut | 1080×1920, 9:16, 30 fps | Recommended range of 15–30 sec |

You can request a different duration. Subtitle timing follows reading pace. Titles, reveals, and other key visual events follow musical cues.

| What you want | What the skill does |
|---|---|
| Add the reference track when publishing | Analyzes a continuous excerpt for beat timing. The export includes the designed sound effects. Use the same recording and align it when publishing. |
| Music in the MP4 | Ask to include the BGM in the final video. The agent mixes the track with the sound effects. |
| No music file yet | Plans the scenes on a silent beat grid. Key actions can still have sound effects. |

See the music guide for excerpt offsets, duration changes, and bar-aligned edits. [Music and beat timing](references/bgm.md)

## Deliverables

| File | Purpose |
|---|---|
| **`out/final.mp4`** | Finished film with Chinese subtitles. |
| **`storyboard.md`** | Reviewable shot plan with visual actions, subtitles, timing, transitions, and sound cues. When a handwritten `storyboard.md` exists, the compiled review goes to `out/storyboard.timeline.md`. |
| `storyboard.json` | Editable storyboard source for rebuilding the film. |
| `out/contact_sheet.jpg`, `out/qc.txt`, `out/sfx_report.txt` | Shot overview, format and timing checks, and sound effect density report. |
| `notes/publish.md` | Title options, description, tags, cover frame, and music alignment notes. |
| `notes/treatment.md`, `notes/style.md`, `notes/sources.md` | Creative treatment, style choices, and sources for factual claims. |
| `out/sample.mp4` | Partial render on request. |

## Styles

Choose a named style or describe the look you want. The catalog has 47 design specifications. The black-and-gold chronicle style includes an executable theme, and the agent implements the other styles from their specifications. [Style list](docs/styles.md) · [Searchable catalog](docs/styles.html)

<details>
<summary>Manual build and render</summary>

Create an episode project from the skill repository. Use the interpreter printed as `PY=` for subsequent Python commands if the script creates a virtual environment.

```bash
python scripts/new_project.py ../my-film --style blackgold-chronicle --venv
cd ../my-film
```

Run `python tools/prepare_bgm.py "my-track.mp3" --target 150` with a reference track or `python tools/silence.py --seconds 150 --bpm 90` for a silent grid.

Write `storyboard.json`, then run `python tools/build.py --no-audio` to generate the review document. Implement and register the scenes in `src/scenes/index.ts`, then run the following commands.

```bash
python tools/build.py
python tools/preview.py --scenes
python tools/preview.py --anchors
python tools/qc_sfx.py
python tools/render.py
python tools/qc.py
```

If FFmpeg or FFprobe is missing, install the system package and rerun the build. [Workflow](SKILL.md) · [Storyboard fields](references/storyboard.md) · [Quality checks](references/qc.md)

</details>

## License and updates

Code and documentation are MIT licensed. See `NOTICE.md` for sound effects, fonts, and other third-party licenses and attribution. [LICENSE](LICENSE) · [NOTICE](NOTICE.md) · [Changelog](CHANGELOG.md)
