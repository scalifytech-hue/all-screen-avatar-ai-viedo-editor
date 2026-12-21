# Video Production Instructions

Use these instructions for every video project. Keep the composition format consistent while following each project's own brief, references, brand, and source media.

## Fixed format

- Produce a vertical `1080x1920`, `30fps` HyperFrames composition.
- Keep the creator keyed or otherwise composited and anchored continuously in the lower foreground (`y: 1140–1920`). Do not place captions or graphics over the creator.
- Keep graphics, diagrams, B-roll, and transitions in the upper stage (`y: 120–960`).
- Reserve the middle band (`y: 1010–1120`) for centered, timed caption pills. Group captions into 2–4 words where practical, and highlight each active spoken word in the project's accent color (pink in the default look). Keep captions and graphics clear of each other and the creator.
- Use the project's requested brand palette, background treatment, logos, and visual assets. If none are provided, use the existing purple/magenta look only as a starting point. Do not add unrequested attribution or watermarks; include user-requested branding.
- Hebrew is the default spoken language. Use the project's specified language when different, with correct text direction and isolated LTR spans where needed.

## Start or resume a project

- Before production, confirm the source video and intended output filename. The name must be a single valid Windows filename; add `.mp4` only if omitted. Verify that the source is readable and has the required audio/video. Treat the original as read-only; do not assume any default source file is the user's selection.
- Green-screen footage is the expected starting point. If the supplied footage has no green screen, use an appropriate background-removal or compositing method and check the edges.
- For a new video, use `projects/<output-stem>/`. Check for a name collision before creating the project. For an existing video, continue in its established project directory.
- Read the selected project's `STATUS.md` before resuming. Record the source path, output name, verified stage, review/delivery state, and next action; keep it current as work progresses.
- Keep project code, configuration, assets, generated media, and render history inside the selected project. Keep source originals and shared references read-only in their existing locations. See [VIDEO_PROJECT_ISOLATION.md](VIDEO_PROJECT_ISOLATION.md) for directory conventions and [setup.md](setup.md) for environment setup.

## Production workflow

1. **Prepare media:** Review the project references and editing guidance. Trim dead air before transcription so timings remain aligned. Prepare a keyed or otherwise composited creator layer and a word-timed transcript in the project's language.
2. **Storyboard:** Before building graphics, map the narration to exact transcript times and create `processed/storyboard.json`. Use a clear visual to demonstrate each idea; do not repeat full narration as on-screen graphics. Aim for a meaningful visual change every 2–4 seconds, using concise labels and evidence that fits the project.
3. **Build:** Create the composition from the storyboard and project assets. Use deterministic, seekable GSAP timelines registered with HyperFrames. Every graphics beat needs a crisp entrance, subtle purposeful idle motion, and a clean exit or transition. Keep the creator, caption, and graphics zones distinct.
4. **Sound and QA:** Normalize dialogue. Place restrained transition SFX around `-20 dB`; optionally add ambient music around `-28 dB`, ducked under dialogue. Run HyperFrames lint and check for social safe-zone issues (keep interactive UI clear of the bottom 20% and right 15%). Capture at least six review frames under workspace `out/snapshots/<output-stem>/` and inspect them for phone-size legibility, correct timing, clean Hebrew/RTL rendering where applicable, safe areas, and no overlap between graphics, captions, and creator.
5. **Preview and deliver:** Preview the composition and get approval before the final render. Render the approved master to workspace `out/<output-name>.mp4`. Do not overwrite an existing output without confirmation. Verify its filename, dimensions, frame rate, and audio.

For a clean, single-take master, skip rough-cut editing. If the source needs editorial cuts, determine and confirm them before locking transcript and storyboard timing.

## Specialized guidance

- Use [EDITING_STYLE_GUIDE.md](EDITING_STYLE_GUIDE.md) to choose relevant reference examples and visual treatments; references inform the edit but do not override the fixed format or project brief.
- Use [HEYGEN_VOICE_DELIVERY_TAGS.md](HEYGEN_VOICE_DELIVERY_TAGS.md) only when preparing a script for expressive HeyGen Voice delivery.
- Use available HyperFrames and media skills when relevant. If required tools or skills are missing, follow [setup.md](setup.md); report blockers rather than silently skipping validation.
