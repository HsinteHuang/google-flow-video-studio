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
4. **Tiered Resolution & Credit-Saving Strategy (保住人臉＋省點數分級)**:
   - **Close-Up / Medium Shots (`近景／特寫`)**: Generate 1 candidate first with **Omni Flash 1.2 `360p` draft** (`640×360` / `360×640`, **8 credits**). Once transition and Taiwanese Mandarin speech are verified, click **Download → `720p` upscale** (`1280×720` / `720×1280`; Pro accounts cost 0 extra credits; free accounts get 50 daily credits and `360p` download only).
   - **Wide / Crowd / Small-Face Shots (`遠景／群戲小臉`)**: **Generate directly at `720p` (`24 credits`)**—`360p` smears small background faces beyond recovery even after upscaling.
   - **Download Wait Warning**: `720p` upscaling takes **20 seconds to 2 minutes**. **Do not switch to another video clip before the download completes**, or the download will be canceled.
   - **Final High-Res**: `1080p` (`1920×1080` / `1080×1920`) or `4K` (`3840×2160` on Google AI Ultra).

## Bilingual Prompt Structure (結構 3｜首尾幀動態、台詞與鎖定鏡頭)

For every segment `01..N`, output a **Bilingual Google Flow Prompt Block**:

- **繁體中文（參考與編修）**：`從首幀自然過渡到尾幀，[誰全程站著/坐著完成什麼動作，不要穿過椅子或任何人]，說：「[15字以內台灣中文台詞]」（台灣中文自然發音），[鏡頭運動或鏡頭固定，不要切換角度]，[環境音效，無背景音樂]，無畫面文字。`
- **English（Google Flow 複製貼上用）**：`Smoothly transition from start frame to end frame as [character stays standing/sitting and performs continuous action without clipping through chairs or people], speaking in natural Taiwanese Mandarin Chinese: "[short dialogue <= 15 chars]" [Camera move or static camera, do not cut or switch camera angles]. Audio: [ambient sound and SFX], no music, no on-screen text.`

## Prompt Writing Rules

1. **Position, Posture & Anti-Clipping**: Flow does not remember character positions from the previous shot. Explicitly state who is where, standing or sitting, and add anti-clipping cues (e.g., `全程站著，不要穿過椅子或任何人` / `without clipping through chairs or people`).
2. **Camera Lock for Frames Mode**: End First-Last Frame prompts with **`鏡頭固定，不要切換角度`** / `Static camera, do not cut or switch camera angles` (unless performing one deliberate continuous move) so Flow does not cut away and break Start/End Frame continuity.
3. **Motion Delta Only**: Describe only the motion, expression shift, and physics between Start Frame and End Frame. Do **not** re-describe static background objects already visible in the frames.
4. **Embed Short Dialogue (`<= 15` Chars)**: Keep spoken dialogue inside 10s clips to **<= 15 Traditional Chinese characters** so lines finish cleanly without clipping. Always embed lines in quotes (`說：「...」`) with `spoken in natural Taiwanese Mandarin Chinese`.
5. **Audio & Text Hygiene**: Specify concrete SFX/ambience (e.g., paper slide, footsteps), and append `no music, no on-screen text` whenever layering an external BGM track or avoiding garbled AI text.
6. **Fix Minor Flaws via Video-to-Video**: If a generated clip has great motion but one small issue, use **Omni Flash 1.2 Video-to-Video editing** (up to `10s`, or `15s` on paid plans) instead of regenerating from scratch.

## Output Naming

Save downloaded segment clips immediately as:
`<NN>_seg<NN>_<start>s-<end>s_03_video_<action_slug>.mp4`
