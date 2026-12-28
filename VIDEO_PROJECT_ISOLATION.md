---
name: video-project-isolation
description: Select the correct HyperFrames project and keep each video's editable files, GSAP code, media, intermediates, and exports independent.
---

# Video project isolation

Use this guide when starting, reopening, or building a video. Follow the intake and output requirements in [agents.md](agents.md).

## Select the project

1. For a new video, resolve the avatar path and output name supplied by the user. Validate the source and derive the output stem by removing the `.mp4` extension. Use `projects/<output-stem>/` as the HyperFrames root.
2. For an existing edit, open its existing project root. `projects/test1/`, `projects/test1- scalify theme/`, and `bibas-cut/` each hold a separate edit. The workspace root holds shared production guidance and workspace-wide inputs and outputs.
3. Before running a build, check the working directory, `index.html`, and `hyperframes.json`. Inspect the build script for generated entry points and hardcoded paths. Edit the underlying source files when the build generates `index.html`.

## Place and reuse files

| Project-relative location | Put here |
| --- | --- |
| `index.html`, `hyperframes.json` | This video's HyperFrames entry point and settings. |
| `src/` | Editable styles, GSAP animation logic, build scripts, and templates. |
| `compositions/`, `compositions/components/` | Scene HTML and reusable motion blocks, following the project's configured paths. |
| `assets/` | Local GSAP library, fonts, final proof images, B-roll, and other assets used to play or render the video. Use `assets/sfx/` and `assets/music/` for sound assets. |
| `processed/` | This video's trimmed and keyed avatar, normalized dialogue, transcript, storyboard, and working crops. Regenerate derivatives when the source or trim changes. |

Keep supplied originals and style references at their existing paths. Copy reusable libraries, components, or media into the selected project before adapting them. Bring any assets a copied component needs, verify that evidence fits the current script, and update the project-relative references. Use the selected project's own transcript and storyboard as the timing source.

For example, `assets/gsap.min.js` is the GSAP runtime. A scene's entrance and exit timing belongs in that project's `src/` or in the owning file under `compositions/`.

## Start a new composition with Template 2

Copy [layout.css](templates/template-2/layout.css) into the new project's `src/` as `template-2.css`. Load it from `index.html` or from the source template that generates the entry point. Copy the applicable [brand palette](brand/brand.json) into the project, along with any font assets it uses. Map project colors to the starter's CSS variables when the palette differs from its defaults.

Add `template-2` to the root composition. Mount the timed scenes inside `template-2__graphics`, apply `template-2__presenter` to the keyed video itself, and use `template-2__captions` for the timed captions host. Use `template-2__caption-pill` and toggle `is-active` on the spoken word with the project's seekable timeline. Text direction and type remain project styles. Use normal HyperFrames clip timing attributes and track indices. CSS z-index controls paint order.

Set the presenter size and position variables in project CSS after inspecting the keyed footage. Check actual hair, hips, and hand positions during motion. Place each beat's readable content in the remaining space using the [Template 2 layout guide](EDITING_STYLE_GUIDE.md#template-2-layout).

## Verify and deliver

- Check that every media and component reference resolves within the selected project and that the build targets its own files.
- Run HyperFrames checks and preview from that project's root. Review the intended avatar, captions, and graphics in the preview before rendering.
- Keep snapshots in workspace `out/snapshots/<output-stem>/` and render the master to workspace `out/<output-stem>.mp4`. When running from a project folder, pass the absolute workspace destination to the render command. Follow the replacement rule in [agents.md](agents.md) if a master already exists.
