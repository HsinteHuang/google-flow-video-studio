---
name: 01-flow-preproduction-planner
description: Stage 1 of Google Flow Video Studio: topic selection, 3 catchy title/concept proposals, project parameters, 3-act story & production scriptwriting, deterministic 10-second auto-segmentation via scripts/plan_segments.py, storyboard table, and numbered English filename standard. Use when starting a new Google Flow video project or splitting a target duration into 4s/6s/8s/10s segments.
allowed-tools: execute_bash write_to_file
---

# Flow Preproduction Planner (前期企劃與自動分段)

Plan the creative foundation, script, deterministic 10-second segments, and numbered English filenames for a Google Flow video project.

## When to Use

- User wants to brainstorm a video topic, title options ("劇名/標題"), story, or production script for Google Flow
- User specifies a target duration (e.g., 30s, 40s, 60s, 90s) and needs it split into Google Flow-compatible segments
- User needs a storyboard table and standardized numbered English filenames

## Step 1: Topic Selection & Project Parameters

Gather or confirm these 6 parameters before drafting the story (if open-ended, proactively propose **3 catchy title/theme concepts** with target audience and visual tone):

1. **Theme, Title & Genre**: Core topic, catchy title options ("劇名/標題"), target audience, and emotional tone
2. **Total Duration (seconds)**: Target runtime (e.g., `30s`, `45s`, `60s`, `90s`)
3. **Aspect Ratio**: `16:9` (landscape for YouTube/desktop) or `9:16` (vertical for Shorts/Reels)
4. **Visual Style**: Live-action cinematic, Q-version chibi (Q版可愛風), 3D animation, anime, documentary, etc.
5. **Generation Mode**: Default to **Frames** (Start + End Frames) for tightest continuity; offer Start-Frame-Only, **Ingredients** (`@AssetName` character/object references), or Text-to-Video if speed is prioritized
6. **Project Slug**: Short English `snake_case` slug (e.g., `taipei_rainy_cafe`) for all filenames

## Step 2: Story & Production Scriptwriting

1. Write a concise **Theme Story** (3-act or Hook-Body-Climax-Resolution arc) scaled to total duration `T`.
2. Convert the story into a **Production Script** per segment containing:
   - **Scene Heading**: Location, Time of Day, Lighting
   - **Visual Action & Blocking**: Subject movement and framing
   - **Spoken Dialogue / Narration**: Written in quotes (ready to embed into Stage 3 prompts), plus SFX and ambience cues. Keep spoken dialogue to **<= 15 Traditional Chinese characters per 10s segment** (max ~25–35 chars for narration) so speech finishes cleanly without clipping.
   - **BGM Notes**: Mood, tempo (BPM), and dynamic arc

## Step 3: Auto-Calculate 10-Second Segments

Run `scripts/plan_segments.py` (located in this skill's `scripts/` directory) to deterministically compute timecodes, Google Flow model recommendations, and filenames:

```bash
python3 scripts/plan_segments.py --duration <TOTAL_SECONDS> --project <project_slug> --locations <loc_slugs...> --characters <char_slugs...> --bgm-mood <mood_slug>
```

### Google Flow Segmentation & Model Rules

- **Segment Count**: Split total duration `T` into `N = ceil(T / 10)` segments of up to 10 seconds each.
- **Omni Flash 1.2 (Default for 10s & Chinese Speech)**: Supports `3s–10s` clips directly on free accounts (50 daily credits); **Omni Extend** (manual trigger on **Plus / Pro / Ultra** paid plans—does not auto-activate) extends a base clip up to `15s`. Supports Start + End Frames, Ingredients at any length, custom voices, and `360p` draft mode (`8` credits vs `24` credits at `720p`).
- **Veo 3.1 (Lite / Legacy)**: Supports `4s`, `6s`, or `8s` clips (Text-to-Video and Frames), `8s` only for Ingredients, and `Extend` on `8s` Veo 3.1 clips (generated with Veo 3.1 Lite). Note: Veo 3.1 Fast/Quality & Omni Flash 1.1 retire Dec 5, 2026—prefer **Omni Flash 1.2** or **Veo 3.1 Lite**.
- **Remainder Segments**: If `T` is not a multiple of 10, use the nearest valid clip length (`4s`, `6s`, `8s`, or `10s`) and trim in **Scenebuilder** or an external editor.
- **One Move, One Action**: Keep **one camera move** (or static camera lock) and **one primary action** per 10s segment to prevent subject morphing.
- **Storyboard Table**: Present the breakdown in a compact Markdown table:
  `Segment | Timecode | Shot Type (Close/Wide) | Action + Dialogue Summary | Start / End / Video Filenames`

## Step 4: Numbered Human-Readable English File Naming Standard

All assets across Stages 2–4 MUST use zero-padded numeric prefixes and `snake_case` English slugs (no spaces or non-ASCII characters):

- **Empty Location References**: `00_loc_<NN>_<location_slug>.png`
- **Character Turnaround Sheets**: `00_char_<NN>_<character_slug>_turnaround.png`
- **Cover Card**: `00_cover_01_<project_slug>.png`
- **Start Frames**: `<NN>_seg<NN>_<start>s-<end>s_01_start_<scene_slug>.png`
- **End Frames**: `<NN>_seg<NN>_<start>s-<end>s_02_end_<scene_slug>.png`
- **Segment Videos**: `<NN>_seg<NN>_<start>s-<end>s_03_video_<action_slug>.mp4`
- **Background Music**: `90_bgm_01_<mood_slug>_<T>s.mp3`
- **Ending Card**: `98_ending_01_<project_slug>.png`
- **Final Assembled Video**: `99_final_<project_slug>_<T>s.mp4`
