---
name: 04-flow-bgm-and-post
description: Stage 4 of Google Flow Video Studio: designing full-length instrumental-only background music (BGM) prompts in Traditional Chinese and English, plus assembling cover, segment clips, BGM (20%-30% volume with fade-in/fade-out), and ending card in Scenebuilder or external editors (e.g., CapCut) into the final video.
allowed-tools: write_to_file
---

# Flow BGM & Post-Production Mixing (純器樂背景音樂與剪輯混音)

Design an instrumental-only BGM track that matches the video's emotional arc and assemble all numbered assets into the final deliverable.

## When to Use

- User needs a full-length instrumental BGM prompt matching total video duration `T`
- User is ready to assemble `00_cover_...`, `NN_segNN_..._03_video_...`, `90_bgm_...`, and `98_ending_...` into `99_final_...`

## Step 1: Instrumental-Only BGM Design

Design one cohesive BGM track spanning total duration `T` with matching **genre, tempo (BPM), lead/backing instrumentation, and dynamic arc** (intro -> build -> climax -> outro).

- **Strict Rule**: Always enforce **instrumental only / 無人聲** so music never clashes with Taiwanese Mandarin dialogue or narration.
- **Filename**: `90_bgm_01_<mood_slug>_<T>s.mp3`

### Bilingual Prompt Template: Instrumental BGM

- **繁體中文**：`[曲風與情緒]，[節奏 BPM]，[主要樂器編制]，[總長度與起承轉合動態：前奏溫柔鋪陳、中段情緒推升、尾聲漸弱收束]，純器樂無人聲，適合當作影片底噪配樂。`
- **English**：`[Genre and mood], [tempo BPM], [lead and backing instruments], [duration and dynamic arc: gentle intro, emotional build, soft outro fade], instrumental only, no vocals, suitable as background underscore.`

## Step 2: Assembly & Audio Mixing

1. **Sequence Assembly**:
   - **Step A — Google Flow Scenebuilder**: Arrange, reorder, and trim segment clips (`01_seg01_...` through `<NN>_seg<NN>_...`) in strict numeric order, preview continuity, and export the stitched video sequence.
   - **Step B — External Editor (e.g., CapCut, Premiere, DaVinci Resolve)** *(required for external BGM mixing & title cards)*:
     1. Place `00_cover_01_<project_slug>.png` at the start (`1.5s–2.5s`, add title text overlay in the reserved negative space).
     2. Insert the sequenced/trimmed segment clips (`01_seg01_...` to `<NN>_seg<NN>_...`).
     3. Place `98_ending_01_<project_slug>.png` at the end (`2s–3s`, add "謝謝收看" / CTA overlay).
2. **Audio Mixing Rules**:
   - Add `90_bgm_01_<mood_slug>_<T>s.mp3` on a separate audio track in your external editor.
   - Lower BGM volume to **20%–30%** underneath spoken dialogue/narration.
   - Apply **Fade-In** at the start and **Fade-Out** at the ending card.
3. **Quality Review**:
   - Watch once **without sound** (check visual continuity and cuts) and once **without picture** (check dialogue clarity, SFX balance, and BGM ducking).
4. **Final Export & SynthID Disclosure**:
   - Export as `99_final_<project_slug>_<T>s.mp4`.
   - **SynthID Disclosure**: Google Flow outputs embed a **SynthID** watermark—when uploading to YouTube or social platforms, remember to check the **"AI-generated or altered content" (AI 生成或修改內容)** disclosure label.
