# Video Production Instructions

Use these instructions for every video project. Keep the composition format consistent while following each project's own brief, references, brand, and source media.

## Fixed format

- Produce a vertical `1080x1920`, `30fps` HyperFrames composition.
- Use **Template 2** for new videos. Center the keyed presenter in the foreground, framed from head to hips with room for natural hand gestures. Start with the hairline near `y: 400–460` and the hips at the bottom edge. Set the crop using the visible subject in the source footage. If the source lacks the lower torso, use the fullest available crop and flag the limitation during preview.
- Build one continuous scene with the background, motion graphics and B-roll behind the presenter. Use the open space beside the head and shoulders or above the head for readable material. Decorative lines, glows, and chart shapes can pass behind the body. Position important labels and evidence outside the presenter's moving silhouette.
- Place centered timed caption pills in a clear pocket above the presenter, starting around `y: 155–265`. Group 2–4 words where practical and highlight the active word in the project's caption highlight color. Check the widest caption group and keep the anchor stable across the edit.
- Use the [Template 2 layout starter](templates/template-2/layout.css) in new projects. Apply these same framing and layer rules when adapting code from a previous edit.
- Use the project's requested brand palette, background treatment, logos, and visual assets. When the project brief leaves a brand choice open, use the shared [brand configuration](brand/brand.json) and [video brand preferences](brand/preferences.md). Do not add unrequested attribution or watermarks; include user-requested branding.
- Hebrew is the default spoken language. Use the project's specified language when different, with correct text direction and isolated LTR spans where needed.

## Start or resume a project

- Before production, confirm the source video and intended output filename. The name must be a single valid Windows filename; add `.mp4` only if omitted. Verify that the source is readable and has the required audio/video. Treat the original as read-only; do not assume any default source file is the user's selection.
- Green-screen footage is the expected starting point. If the supplied footage has no green screen, use an appropriate background-removal or compositing method and check the edges.
- For a new video, use `projects/<output-stem>/`. Check for a name collision before creating the project. For an existing video, continue in its established project directory.
- Read the selected project's `STATUS.md` before resuming. Record the source path, output name, verified stage, review/delivery state, and next action; keep it current as work progresses.
- Keep project code, configuration, assets, generated media, and render history inside the selected project. Keep source originals and shared references read-only in their existing locations. See [VIDEO_PROJECT_ISOLATION.md](VIDEO_PROJECT_ISOLATION.md) for directory conventions and [setup.md](setup.md) for environment setup.

## Production workflow

1. **Prepare media:** Review the latest `test1` edit and the relevant reference-video clips listed in the [editing guide](EDITING_STYLE_GUIDE.md#start-here), including any references supplied for the new project. Trim dead air before transcription so timings remain aligned. Prepare a keyed or otherwise composited creator layer and a word-timed transcript in the project's language.
2. **Storyboard:** Map the narration to exact transcript times in `processed/storyboard.json` before building. Record where each visual reads around the presenter and which parts can pass behind the silhouette. Use concise labels and evidence. Aim for a meaningful visual change every 2–4 seconds.
3. **Build:** Create the composition from the storyboard and project assets. Use deterministic, seekable GSAP timelines registered with HyperFrames. Give each graphics beat a crisp entrance, subtle idle motion, and a clean exit or transition. Use CSS paint order for depth and keep the presenter visible throughout.
4. **Sound and QA:** Normalize dialogue. Place restrained transition SFX around `-20 dB`; optionally add ambient music around `-28 dB`, ducked under dialogue. Run HyperFrames lint and keep interactive UI clear of the bottom 20% and right 15%. Capture at least six review frames under workspace `out/snapshots/<output-stem>/`. Check head-to-hips framing, key edges, hand gestures, label and caption clearance through movement, phone-size legibility, timing, and Hebrew/RTL rendering where applicable.
5. **Preview and deliver:** Preview the composition and get approval before the final render. Render the approved master to workspace `out/<output-name>.mp4`. Do not overwrite an existing output without confirmation. Verify its filename, dimensions, frame rate, and audio.

For a clean, single-take master, skip rough-cut editing. If the source needs editorial cuts, determine and confirm them before locking transcript and storyboard timing.

## Default editing style

- Use [Template 2](EDITING_STYLE_GUIDE.md#template-2-layout) for framing, depth, and graphic placement. Use [`test1`](EDITING_STYLE_GUIDE.md#test1-pacing-and-motion-reference) for pacing, motion, visual storytelling, and caption readability.
- In the storyboard, give each beat a clear first focal point, a visible action or result, and the spoken cue that makes it land. Vary graphic scale and composition as well as motion. When consecutive graphics enter with a horizontal slide, alternate sides by default. Use direct cuts, vertical moves, scale changes, and actions within a held graphic where they fit the narration.
- Watch the sequence at normal speed for repeated entrances, repetitive layouts, and missed cue words. Check the widest caption groups at phone size.

## Specialized guidance

- Use the [reference-video log](EDITING_STYLE_GUIDE.md#reference-log) to choose and watch relevant examples for the new video's major visual decisions. Record the source clip, timestamp, and technique to adapt in the storyboard. Follow the fixed format and project brief when adapting any reference.
- Use [HEYGEN_VOICE_DELIVERY_TAGS.md](HEYGEN_VOICE_DELIVERY_TAGS.md) only when preparing a script for expressive HeyGen Voice delivery.
- Use available HyperFrames and media skills when relevant. If required tools or skills are missing, follow [setup.md](setup.md); report blockers rather than silently skipping validation.
