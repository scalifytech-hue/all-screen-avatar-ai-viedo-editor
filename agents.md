# Video Production Standard (Hebrew Talking-Head + Motion Graphics)

> **Environment fallback.** If a required folder, binary (Node/FFmpeg/Chromium), or HyperFrames skill is missing, follow [setup.md](setup.md). Use the directory contract below when setting up a new video.

## 1. Required Inputs and Directory Contract

### Before starting a new video

Require both of these from the user before starting production:

1. **Source avatar video path.** Accept an absolute path or a path relative to this workspace. Verify that the specified file exists, is readable, and contains video and audio. Treat the original as read-only wherever it lives. Use `raw/avatar_green.mp4` only when the user explicitly identifies it as the source.
2. **Output name.** Accept a filename with or without `.mp4`. Use the supplied name, adding `.mp4` only when omitted, for the final file in workspace `out/`. The name must be a single valid Windows filename. If that final file already exists, confirm replacement or get a different name before overwriting it.

If either input is missing or invalid, request the missing input or correction before ingesting the source or creating production files. Use inputs the user has already supplied for this video. When resuming a known edit, recover the two inputs from the existing job or conversation and ask only about missing or unclear values.

### Choose the project root

Use [VIDEO_PROJECT_ISOLATION.md](VIDEO_PROJECT_ISOLATION.md) when creating or reopening a video project and placing its source files, dependencies, and assets.

Create each new video as a standalone HyperFrames project in `projects/<output-stem>/`, where the stem is the output name without `.mp4`. Reopen that directory when resuming the video. If a directory with that stem already belongs to a different edit, resolve the name collision with the user before writing to it.

Keep each existing edit in its current location. The workspace root, `bibas-cut/`, and `style_ref_recreation/` already have their own `index.html` and `hyperframes.json`. Run project commands from the directory for the selected edit. Inspect the existing entry point and build scripts before editing. For example, the root project and `bibas-cut/` generate `index.html` from files under `src/`.

Open the selected project's `STATUS.md` when resuming an edit. For a new edit, create it after validating the required inputs. Record the original source path, intended output filename, last verified stage with links to its artifacts, any outstanding or unverified review or delivery status, and the next action. Update it when a stage or review changes that next action. Label inferred paths and unverified approvals explicitly.

### Workspace folders

| Folder | Purpose and how to use it |
| --- | --- |
| `raw/` | Originals supplied for production. Read the exact file the user selected. Keep original source files in place and write derivatives to the selected project's `processed/`. |
| `reference/` | Read-only editing references. Use `reference/style_ref.mp4` for the single-reel study and `reference/bibas - refrence/` for the Bibas collection. Start with [EDITING_STYLE_GUIDE.md](EDITING_STYLE_GUIDE.md) and open the relevant source clips at the logged timestamps. Put new reference analysis in the selected project's `processed/reference-analysis/`. |
| `projects/` | Standalone projects for new named videos. Create the folder when the first new project needs it. Each video keeps its own editable composition, assets, and intermediates here. |
| `assets/` | Assets for the existing root edit, including Heebo, GSAP, proof images, and SFX. Reuse suitable files by copying them into a new project's corresponding `assets/` folders. Check that any proof capture actually supports the new script. |
| `compositions/` | HyperFrames blocks and reusable components for the root project. Check `compositions/components/` for an existing pattern such as `number-pop-in.html` before creating one. Copy selected components into the new project and verify their dependencies. |
| `src/` | Editable implementation of the existing root edit. Includes composition CSS, motion JS, and build/transcript scripts. When a project generates `index.html`, change the relevant source files and rebuild. |
| `processed/` | Generated files for the existing root edit. Contains processed avatar media, dialogue, transcript, storyboard, and reference analysis. Browser profiles, dependency caches, and model files here are tool support files. Verify source identity and timing before reusing generated media or transcripts for an edit. |
| `out/` | Delivery location for final named MP4s. The root edit already has checks and review frames here. For new videos, keep QA frames under `out/snapshots/<output-stem>/` and use a job-specific directory or name for other review files. |
| `renders/` | Existing HyperFrames render history and accompanying metadata. Use `out/<output-stem>.mp4` as the delivery path for new videos. |
| `bibas-cut/` | Existing standalone Bibas-inspired edit. Use its own sources and build if asked to revise it. Its implementation is also a local example of the standalone project layout. |
| `style_ref_recreation/` | Existing standalone study of `reference/style_ref.mp4`. Read [DIRECTOR.md](style_ref_recreation/DIRECTOR.md) and its `analysis/` for motion and timing details. Its `tools/` and local assets belong to that study. |
| `.agents/` | Local agent skills. Read the relevant `SKILL.md` files in `.agents/skills/` for the requested stage. |
| `.hyperframes/` | HyperFrames-managed project state, history, previews, and check artifacts. Use the tool's normal commands to update it. |
| `.thumbnails/`, `.transcode-cache/`, `.waveform-cache/` | Tool-managed preview images, media proxies, and audio waveform data. Keep project assets and deliverables in their designated folders. |
| `.git/` | Git repository metadata. Use Git commands for repository operations. |

### Inside the selected project

Paths in the production stages are relative to the selected project root unless marked as workspace paths.

| Path | What goes there |
| --- | --- |
| `index.html`, `hyperframes.json` | HyperFrames entry point and project configuration. Keep the entry point at the project root and use project-relative media paths. |
| `src/` | Editable CSS, JS, build scripts, and source templates used to generate the entry point when applicable. |
| `compositions/`, `compositions/components/` | Editable scenes, timed blocks, and reusable components. Follow the selected project's configured paths. |
| `assets/`, `assets/fonts/`, `assets/sfx/` | Render-ready screenshots, diagrams, logos, B-roll, fonts, and sound cues. Store music in `assets/music/` when used. Keep the assets needed for playback local to the project. |
| `processed/` | Generated working files for this source, including `avatar_trimmed.mp4`, `avatar_keyed.webm` or `.mov`, normalized `dialogue.wav`, `transcript.json`, `storyboard.json`, and temporary evidence crops. Put final selected proof images used in the composition in `assets/`. |

---

## 2. Canvas, Fonts & Directionality
- **Dimensions & Frame Rate:** `1080x1920` (9:16 vertical), `30fps`.
- **Typography:** Import Google Font `Heebo` (weights `400`, `700`, `900`) in `index.html`.
- **RTL / LTR Handling:** Set `dir="rtl"` on all Hebrew text and caption containers. Wrap English brand names, URLs, code snippets, and numbers/currency in `dir="ltr"` spans so punctuation and numbers never invert.
- **No Headers or Watermarks:** Do NOT render any top brand header, attribution subtitle ("מבוסס על ריל של..."), or bottom watermark text anywhere on the canvas.

---

## 3. Visual Theme & Color Tokens
- **Background:** Deep dark purple radial gradient (`#1A0A36` center to `#0A0314` edges) with subtle animated grid/glow accents.
- **Primary Card Surface:** `rgba(28, 12, 58, 0.85)` with `1.5px solid rgba(168, 85, 247, 0.45)` and soft purple box-shadow glow.
- **Accent / Active Highlight:** Neon magenta-pink (`#E11D8F` / `#EC4899`) pill badges with bold white text and outer pink glow.

---

## 4. Fixed 3-Zone Layout (No Top/Bottom Headers)
1. **Main Graphics Stage (`y: 120px–960px`):**
   - Rounded container (`border-radius: 28px`, width `940px`, centered horizontally inside the top safe zone).
   - Dedicated purely to dynamic visual storytelling (UI mockups, visual metaphors, comparisons, animated data, B-roll, and diagrams) that change every 2–4 seconds synced to the script.
   - *Full-Screen Proof Cutaways:* For web pricing, articles, or GitHub star callouts, temporarily expand a darkened webpage/repo layer (`opacity: 0.35`) behind floating neon-pink callout badges.
2. **Word-by-Word Caption Pill (`y: 1010px–1120px`):**
   - Centered dark translucent pill (`rgba(15, 7, 30, 0.85)`, subtle border) showing 2–4 Hebrew words at a time (`dir="rtl"`).
   - Highlight the active spoken word inside a glowing `#E11D8F` pill synced to `processed/transcript.json`.
3. **Avatar Foreground (`y: 1140px–1920px`):**
   - Centered keyed HeyGen avatar (chest/shoulders up) anchored continuously in the bottom foreground like a creator talking-head video, with zero text overlays on top.

---

## 5. Production Pipeline (5 Active Stages)

### Stage inputs and outputs

Use the selected project's artifacts for each handoff. Paths are project-relative unless marked as workspace paths.

| Stage | Inputs | Outputs |
| --- | --- | --- |
| 01 Ingest & Prep | Verified original avatar path and output filename, workspace [editing guide](EDITING_STYLE_GUIDE.md), and the reference clips relevant to the script | `processed/avatar_trimmed.mp4`, alpha-channel `processed/avatar_keyed.webm` or `.mov`, word-timed `processed/transcript.json`, and `processed/reference-analysis/` when needed |
| 02 Rough Cut (skipped) | Locked trimmed avatar from Stage 01 | The Stage 01 trim passes directly to the remaining stages |
| 03 Storyboard | Word-timed `processed/transcript.json`, workspace [editing guide](EDITING_STYLE_GUIDE.md), and relevant reference analysis | `processed/storyboard.json` with timed visual beats and concrete visual ideas |
| 04 Edit & Visual QA | Storyboard for visual beats, transcript for caption timing, keyed avatar, and project assets and components | Editable composition and `index.html`, lint and check results, and at least six reviewed frames in workspace `out/snapshots/<output-stem>/` |
| 05 Sound | Trimmed avatar audio, composition cue timing, SFX, and music when used | Normalized `processed/dialogue.wav` and composition audio cues for SFX and any music |
| 06 Preview & Final Render | Built composition with audio, visual QA results, confirmed output filename, and preview approval before rendering | Review preview and, after approval, a verified MP4 at workspace `out/<output-stem>.mp4` |

### Stage 01 — Ingest & Prep (`/media-use` + `/reverse-any-video`)
- Read `/hyperframes` first to enforce the seekable GSAP composition contract (`paused: true` timelines registered to the composition).
- Read [EDITING_STYLE_GUIDE.md](EDITING_STYLE_GUIDE.md) and select the references relevant to the script. Use `/reverse-any-video` to inspect transitions, glassmorphism, and pacing where closer frame analysis is needed. Save new analysis under the selected project's `processed/reference-analysis/` and follow the project's header and watermark rules.
- Trim leading and trailing dead air from the user-specified source avatar video into `processed/avatar_trimmed.mp4` **before** transcribing so timestamps stay locked.
- Key out the green screen with clean edge despill into an alpha-channel video (`processed/avatar_keyed.webm` or `.mov`).
- Transcribe the trimmed Hebrew audio with Whisper word-level timestamps:
  `npx hyperframes transcribe processed/avatar_trimmed.mp4 --language he -o processed/transcript.json`

### Stage 02 — Rough Cut (SKIPPED)
- **Skip this stage.** HeyGen avatar exports are clean, single-take master tracks with no flubs or second takes. The trimmed clip (`0s` to `end`) is the locked base timeline.

### Stage 03 — Storyboard (Creative Editor Mode)
Before writing any HTML or CSS, read `processed/transcript.json` like a human creative editor and produce `processed/storyboard.json`:
- **Editing guide.** Use [EDITING_STYLE_GUIDE.md](EDITING_STYLE_GUIDE.md) and its timestamped examples to choose evidence shots, B-roll, animation, and transitions that fit the new script. Follow this production standard for canvas, captions, and avatar placement.
- **Think in Visuals, Not Sentences (Show, Don't Tell):** Analyze what each spoken segment *means* and design a visual that demonstrates the concept. NEVER use the Main Graphics Stage to repeat sentences or paragraphs from the transcript—the caption pill already handles the spoken words.
- **High-Density Visual Beats (Every 2–4 Seconds):** Map every beat to exact start/end timestamps from `processed/transcript.json` with a concrete visual idea (e.g., side-by-side price/feature comparison, animated terminal/code execution, live ticking counter, workflow diagram, mock app UI, or full-screen proof cutaway).
- **Minimal Text Inside Graphics:** Keep text inside stage graphics to punchy 1–3 word labels, icons, badges, or numbers—let layout, icons, and motion carry the meaning.
- **Zero Dead Air Visually:** Ensure no graphic sits idle or repeats across long stretches; every spoken shift triggers a fresh visual beat or state change.

### Stage 04 — Edit & Visual QA (`/hyperframes` + `/hyperframes-registry` + `/hyperframes-cli`)
- Build `index.html` following the 3-zone layout and `processed/storyboard.json`, pulling and customizing dynamic motion blocks from `/hyperframes-registry`.
- **Continuous, Eye-Catching Motion:** Every stage graphic must have a crisp entrance animation, subtle idle life (floating, pulsing glow, animated progress bars, cursor clicks, or ticking numbers), and a clean exit transition—no static slides.
- Sync the Hebrew RTL word-by-word caption pill to the exact word timestamps in `processed/transcript.json` while keeping the keyed avatar anchored at the bottom foreground throughout.
- Run `npx hyperframes lint` and `npx hyperframes check --json` to verify social safe-zone compliance (keeping interactive UI clear of the bottom 20% and right 15% platform overlays).
- Run `npx hyperframes snapshot` at 6+ timestamps across the video and save the QA frames under workspace `out/snapshots/<output-stem>/`. Inspect the PNGs to verify visual appeal, clean Hebrew RTL rendering, and zero overlap between captions, stage cards, and the avatar, fixing any visual defects.

### Stage 05 — Sound (`/media-use`)
- When asked to prepare a script for expressive HeyGen Voice delivery, follow [HEYGEN_VOICE_DELIVERY_TAGS.md](HEYGEN_VOICE_DELIVERY_TAGS.md).
- Normalize avatar dialogue loudness and save the normalized track in `processed/dialogue.wav`.
- Place subtle UI whoosh/pop SFX (`-20dB`) synced to major card transitions and callout entrances.
- Optionally add low-volume ambient background music (`-28dB`) ducked cleanly under the voice.

### Stage 06 — Preview & Final Render (`/hyperframes-cli`)
- From the selected project root, launch `npx hyperframes preview` for human review and apply any timestamp-specific visual tweaks requested.
- Once approved, render from the selected project root with `npx hyperframes render --quality delivery -o "<absolute workspace out path>/<output-stem>.mp4"`. Quote the full destination path so names with spaces work.
- Verify the named MP4 exists in workspace `out/` and contains the expected 1080 × 1920, 30 fps video and its audio. Return the link to that file.
