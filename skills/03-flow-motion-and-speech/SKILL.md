---
name: 03-flow-motion-and-speech
description: Stage 3 of Google Flow Video Studio: writing bilingual (Traditional Chinese + English) Google Flow video motion prompts, motion-delta descriptions, explicit camera moves, embedded Taiwanese Mandarin Chinese dialogue/narration, audio directives (no music, no on-screen text), and 360p-to-1080p credit-saving workflow for Omni Flash 1.2 and Veo 3.1.
allowed-tools: video_generation write_to_file
---

# Flow Motion & Taiwanese Mandarin Speech (動態運鏡與台灣中文發音提示詞)

Generate copy-paste-ready bilingual Google Flow prompts that animate Start/End Frame pairs with clean motion, natural Taiwanese Mandarin speech, and zero credit waste.

## When to Use

- User has Start/End Frame pairs (or Ingredients) and needs Google Flow video prompts
- User needs **Taiwanese Mandarin Chinese** ("台灣中文自然發音") dialogue or narration inside Flow clips
- User wants to optimize Flow credit usage (360p draft -> 720p/1080p final)

## Google Flow UI & Model Rules

1. **Switch Away from Default Image Model**: Flow's prompt box opens on **Nano Banana Pro** (image). Always click the model name and switch to **Video -> Frames** (or **Video -> Ingredients**).
2. **Select the Right Video Model**:
   - **Omni Flash 1.2 (Recommended)**: Best for **10s clips** (supports `3s–10s`), Start + End Frames, **Ingredients at any length** (reference assets via `@AssetName`), and **Taiwanese Mandarin speech / custom voices**.
   - **Veo 3.1 Lite**: Good for straightforward `4s`, `6s`, or `8s` clips (Frames / Text-to-Video) and `Extend` on `8s` clips. Note: in Veo 3.1, **Ingredients mode is `8s` only**; Veo 3.1 Fast/Quality & Omni Flash 1.1 retire Dec 5, 2026.
3. **Omni Extend (Optional, Paid Plans Only — Manual Trigger)**:
   - **Does NOT auto-activate**: Requires a **Google AI Plus / Pro / Ultra** subscription.
   - **How to use**: First generate a base clip (`3s–10s`), then manually click **Extend** on the clip, enter a continuation motion-delta prompt, and choose the extension length (`3s–10s`, up to `15s` total window on paid plans).
4. **Credit-Saving & Resolution Strategy**:
   - Generate **1 candidate first** at **Omni Flash 1.2 `360p` draft mode** (`640×360` for `16:9` / `360×640` for `9:16`, half the credits of `720p`) to verify motion and Taiwanese Mandarin pronunciation.
   - Once verified, upscale/re-generate at **`720p`** (`1280×720` / `720×1280`), **`1080p`** (`1920×1080` / `1080×1920`), or **`4K`** (`3840×2160` / `2160×3840` on Google AI Ultra) for final assembly.

## Bilingual Prompt Structure

For every segment `01..N`, output a **Bilingual Google Flow Prompt Block**:

- **繁體中文（參考與編修）**：`[鏡頭運動：如緩慢推進/平穩左搖]，[主體從首張畫面到尾張畫面的連續動作與表情變化]，[角色開口說出：「台詞內容」，台灣中文自然發音]，[光影與環境物理細節]，[音效與環境音，若有獨立配樂則註明無背景音樂]，無畫面文字。`
- **English（Google Flow 複製貼上用）**：`[Camera move: e.g., Slow push in / Gentle pan left], [continuous subject action and expression transition from start frame to end frame], [character speaks in natural Taiwanese Mandarin Chinese: "dialogue line" / Taiwanese Mandarin narration: "narration line"], [consistent lighting and natural physics], [Audio: ambient sound and SFX, no music, no on-screen text].`

## Prompt Writing Rules

1. **Motion Delta Only**: Describe only the motion, expression shift, and physics between Start Frame and End Frame. Do **not** re-describe static background objects already visible in the frames.
2. **One Camera Move + One Primary Action**: Keep each 10s segment to a single camera move (`static camera`, `slow push in`, `gentle pan left`, `dolly zoom`) and one dominant action to prevent morphing.
3. **Embed Dialogue Directly**: Always place spoken lines in quotes inside the segment prompt itself (never only in a separate footer), keeping lines to **~25–35 Traditional Chinese characters per 10s clip**. Explicitly include `spoken in natural Taiwanese Mandarin Chinese` (e.g., `[Character] speaks in natural Taiwanese Mandarin Chinese: "台詞"` or `Taiwanese Mandarin narration: "旁白"`) so Flow does not default to English or silence.
4. **Audio & Text Hygiene**: Specify concrete SFX/ambience (e.g., rain on glass, footsteps), and append `no music, no on-screen text` whenever layering an external BGM track or avoiding garbled AI text.
5. **Fix Minor Flaws via Video-to-Video**: If a generated clip has great motion but one small issue, use **Omni Flash 1.2 Video-to-Video editing** (up to `10s`, or `15s` on paid plans) instead of regenerating from scratch.

## Output Naming

Save downloaded segment clips immediately as:
`<NN>_seg<NN>_<start>s-<end>s_03_video_<action_slug>.mp4`
