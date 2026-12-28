
<img width="335" height="670" alt="image" src="https://github.com/user-attachments/assets/5d25b69e-f3cb-485d-ac06-901e1c2db8ae" />



# Talking-Head Video Editing Workspace

Use a coding agent and HyperFrames to turn talking-head footage into branded 1080 × 1920 videos at 30 fps. Set up your brand once, then give the agent a clip and an output filename for each edit.

## Quick start

1. **Set up the workspace.** Clone this repository, open its root in your coding agent, and follow [setup.md](setup.md) for Windows or macOS.
2. **Set up your brand.** Tell the agent “Use `BRAND_SETUP.md` to help me set up my video brand.” The agent will work through your palette, logo, caption style, and editing preferences with you. [Brand setup guide](BRAND_SETUP.md)
3. **Add style references if you have them.** Put clips in `reference/` or share links. Use [reference notes](reference/notes.md) to record the moments or techniques you want to carry over.
4. **Start an edit.** Give the agent the path to your talking-head footage and the desired `.mp4` filename. Review the preview before approving the final render.

## Example prompt

Replace the source path and output filename with your own, then paste this into your agent.

```text
Edit my talking-head video at "C:\Videos\founder-intro.mp4" and name the
final file founder-intro.mp4. Follow AGENTS.md and use the workspace brand
settings and reference notes. Show me a preview and wait for my approval
before rendering the final MP4.
```

## Folder structure

`<output-stem>` is the output filename without `.mp4`. For the example above, the editable project is `projects/founder-intro/` and the approved video is `out/founder-intro.mp4`.

```text
├── README.md                            Workspace overview and quick start
├── AGENTS.md                            Production rules for the agent
├── setup.md                             Workspace and tool setup
├── BRAND_SETUP.md                       Guided brand setup
├── EDITING_STYLE_GUIDE.md               Pacing, captions, motion, and references
├── VIDEO_PROJECT_ISOLATION.md           Per-video layout and file handling
├── HEYGEN_VOICE_DELIVERY_TAGS.md         Expressive HeyGen voice delivery
├── brand/
│   ├── brand.json                       Shared colors, fonts, and logo paths
│   ├── preferences.md                   Shared creative direction
│   └── assets/                          Shared fonts and palette reference
├── reference/
│   └── notes.md                         Style references and what to adapt
├── projects/
│   └── <output-stem>/                   Editable project, created for each video
│       ├── STATUS.md                    Progress and review state
│       ├── assets/                      Assets used by this edit
│       └── processed/                   Prepared media, transcript, and storyboard
└── out/
    ├── snapshots/<output-stem>/         Review frames
    └── <output-stem>.mp4                Approved master
```

See the [Editing Style Guide](EDITING_STYLE_GUIDE.md) for pacing, motion, and caption examples. See [Video Project Isolation](VIDEO_PROJECT_ISOLATION.md) for the full per-video layout.
