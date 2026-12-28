# One-Time Workspace Setup & Dependency Check

Execute these steps once to scaffold the project folder and ensure all required binaries, browsers, and HyperFrames skills are installed.

## 1. Create Project Directory Structure
Ensure the following folders exist in the project root:
- `raw/` — Untouched HeyGen green-screen exports (e.g., `raw/avatar_green.mp4`). Never overwrite or delete files here.
- `reference/` — Style and pacing reference Reels (e.g., `reference/style_ref.mp4`).
- `processed/` — Intermediate outputs (`avatar_trimmed.mp4`, `avatar_keyed.webm`, `transcript.json`, `storyboard.json`).
- `assets/` and `assets/sfx/` — Logos, scraped screenshots, icons, and UI sound effects.
- `src/` — Composition source files (`index.html`, `styles.css`).
- `out/` and `out/snapshots/` — Final rendered MP4 deliverables and QA frame captures.
- `.agents/skills/` — Local HyperFrames and custom skills.

For each new composition, use its own `projects/<output-stem>/` folder and install the [Template 2 layout starter](VIDEO_PROJECT_ISOLATION.md#start-a-new-composition-with-template-2) in its source folder.

## 2. Check & Install System Binaries
- Verify `node --version` (requires Node.js >= 22), `ffmpeg -version`, and `ffprobe -version`.
- If FFmpeg or FFprobe is missing, install it using the OS package manager:
  - Windows: `winget install Gyan.FFmpeg`
  - macOS: `brew install ffmpeg`
  - Linux / WSL: `sudo apt update && sudo apt install -y ffmpeg`
- If Node.js is missing or below v22, notify the user or install via `winget install OpenJS.NodeJS.LTS` / `nvm`.

## 3. Initialize HyperFrames & Headless Browser
- If HyperFrames is not yet initialized in the workspace, run `npx hyperframes init --skip-skills`.
- Ensure the headless rendering browser is installed via `npx hyperframes browser ensure`.
- Run `npx hyperframes doctor --json` and resolve any missing system dependency reported.

## 4. Check & Install HyperFrames Skills
- Run `npx hyperframes skills check`.
- If any official skills (`/hyperframes`, `/hyperframes-cli`, `/hyperframes-registry`, `/media-use`, `/reverse-any-video`, `/faceless-explainer`, etc.) are missing or outdated, run:
  - `npx skills add heygen-com/hyperframes`
  - `npx hyperframes skills update`

## 5. Optional Companion Tools (Install Only If Needed)
- If silence trimming requires `auto-editor` beyond FFmpeg `silenceremove`, check `auto-editor --version` (install via `pip install auto-editor`).
- Only if a task requires live web scraping or automated browser screen-recordings, check `codex mcp list` and add Playwright MCP if absent (`codex mcp add playwright npx @playwright/mcp@latest`).
