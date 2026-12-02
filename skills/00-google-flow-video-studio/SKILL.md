---
name: 00-google-flow-video-studio
description: Lightweight master index and orchestrator for the modular Google Flow AI video production pipeline (Omni Flash 1.2, Veo 3.1, and Nano Banana Pro). Use when the user wants an end-to-end Google Flow video workflow or needs routing to the right production stage: preproduction planning & 10s segmentation, visual assets (turnaround sheets, covers, start/end frames), bilingual motion & Taiwanese Mandarin speech prompts, or instrumental BGM & Scenebuilder/post-production mixing.
---

# Google Flow Video Studio (Master Index)

A lightweight orchestrator that routes end-to-end Google Flow AI video production across 4 modular stage skills.

## Modular Skill Map

| Stage | Skill | Primary Responsibility | Key Outputs |
| :--- | :--- | :--- | :--- |
| **1. 前期企劃與分段** | `01-flow-preproduction-planner` | Topic/title options, project parameters, story & script, 10s auto-segmentation (`scripts/plan_segments.py`), filename standard | Story, script, storyboard table, JSON segment plan, numbered English filenames |
| **2. 視覺資產生成** | `02-flow-visual-assets` | Character turnaround sheets (定妝照), cover/ending cards, start & end frame pairs (首尾照片), still-image QA & safety checks | `00_char_...`, `00_cover_...`, `98_ending_...`, `NN_segNN_..._01_start` & `02_end` |
| **3. 動態與台灣中文發音** | `03-flow-motion-and-speech` | Bilingual Google Flow motion prompts, motion-delta rules, embedded Taiwanese Mandarin dialogue, 360p-to-1080p credit-saving workflow | Copy-paste English & Traditional Chinese Flow prompts, `NN_segNN_..._03_video` |
| **4. 配樂與剪輯混音** | `04-flow-bgm-and-post` | Full-length instrumental BGM design & bilingual prompts, Scenebuilder / external editor assembly, 20%–30% BGM ducking & fades | `90_bgm_01_...`, `99_final_...` |

## Routing Rules

- **Full end-to-end request** (e.g., "幫我用 Google Flow 做一支 40 秒短片"): Execute Stages 1 -> 2 -> 3 -> 4 in order, confirming parameters and segment plan in Stage 1 before generating visual assets or video prompts.
- **Single-stage request**: Jump directly to the matching sub-skill (e.g., only need 10s segmentation -> `01-flow-preproduction-planner`; only need start/end frames -> `02-flow-visual-assets`; only need Flow video prompts -> `03-flow-motion-and-speech`; only need BGM & mixing -> `04-flow-bgm-and-post`).

### Stage Handoffs

1. **Stage 1 -> Stage 2**: Pass `project_slug`, `aspect_ratio`, `visual_style`, character descriptions, and segment table.
2. **Stage 2 -> Stage 3**: Pass approved Start/End Frame pairs (or `@CharacterName` Ingredients) and Invariant Descriptor Blocks.
3. **Stage 3 -> Stage 4**: Pass generated `03_video_...mp4` clips, `00_cover_...`, `98_ending_...`, and total duration `T` for BGM & mixing.

### Example Trigger & Worked Example

> 「幫我用 Google Flow 製作一部 40 秒、16:9 的『阿嬤的古早味灶腳』日系溫馨手繪動漫風短片，需要台灣中文發音對白、人物三視圖定妝照、封面封底、首尾照片、中英文對照提示詞與背景音樂。」

- **完整首尾幀實戰範例（20 秒／2 段）**：見 [worked_example_pineapple_law.md](references/worked_example_pineapple_law.md)（鳳梨田大學法學院《被退件的碩士論文計劃書》）。

## Global Google Flow Guardrails

1. **Model & Mode Awareness**: Flow's prompt box defaults to **Nano Banana Pro** (image). Always switch to **Video -> Frames** (or **Ingredients**) before generating video. Use **Omni Flash 1.2** for `3s–10s` clips and Taiwanese Mandarin speech (**Omni Extend** up to `15s` is manual and requires Plus/Pro/Ultra); use **Veo 3.1 Lite** for straightforward `4s/6s/8s` clips (note: Veo 3.1 Fast/Quality & Omni Flash 1.1 retire Dec 5, 2026).
2. **Dual-Lock & Anti-Clipping**: Generate an empty location reference (`00_loc_...`) + turnaround sheets (`00_char_...`, max 5 Ingredients per shot), always edit End Frames from Start Frames, explicitly state character positions/posture + anti-clipping cues, keep dialogue `<= 15` chars per 10s, and lock camera (`Static camera, do not cut or switch camera angles`).
3. **Tiered Resolution & Download Wait**: Close-ups draft at `360p` (8 credits) then download `720p` (wait 20s–2m without switching clips); wide/crowd shots generate directly at `720p` (24 credits). Keep stills `>= 1280×720` / `1920×1080`.
4. **File Naming Continuity**: Every stage MUST follow the zero-padded `snake_case` English naming convention defined in `01-flow-preproduction-planner` (`00_loc_`, `00_char_`, `00_cover_`, `01..N`, `90_`, `98_`, `99_`).
5. **Safety & SynthID Disclosure**: Never depict realistic minors/children, real living celebrities, or graphic violence/gore; avoid close-ups of Chinese text; disclose SynthID AI-generated content when publishing.
