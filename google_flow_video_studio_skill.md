---
name: google-flow-video-studio
description: End-to-end AI video production workflow for Google Flow (Omni 1.2 Flash and Veo 3.1). Use whenever the user wants to plan, script, storyboard, or produce a Google Flow video, including 主題選定 (topic selection), 封面封底 (cover/ending cards), 主題故事 (story), 劇本撰寫 (script), 分鏡拆分 (storyboard), auto-splitting total duration into 10-second segments, 人物定妝照 (character turnaround sheets), 首尾照片 (start/end frames), 台灣中文發音提示 (Taiwanese Mandarin dialogue), 背景音樂 (BGM), bilingual Traditional Chinese/English prompts, and numbered English filenames.
allowed-tools: image_gen video_generation execute_bash write_to_file
---

# Google Flow Video Studio

An end-to-end production pipeline for creating consistent, multi-segment AI videos in Google Flow (Omni 1.2 Flash and Veo 3.1) using character turnaround sheets, 10-second auto-segmentation, start-and-end frame pairs, bilingual prompts (Traditional Chinese and English), and instrumental background music.

## When to Use

- User asks to create, plan, script, or storyboard a video for Google Flow (Omni 1.2 Flash or Veo 3.1)
- User wants to split a target video duration into 10-second segments with start and end frames ("首尾照片")
- User needs character costume turnaround sheets ("定妝照"), cover/ending cards, scene frames, video motion prompts, and BGM
- User requests bilingual (Traditional Chinese + English) Google Flow prompts with numbered human-readable English filenames

## Workflow

### Step 1: Topic Selection, Title Options, and Project Parameters

Gather or confirm these parameters before drafting the story (if open-ended, propose 3 catchy title/theme concepts with target audience and visual tone):

- **Theme, Title, and Genre**: Core topic, catchy title options ("劇名/標題"), target audience, and emotional tone
- **Total Duration (seconds)**: Target runtime (e.g., 30s, 60s, 90s)
- **Aspect Ratio**: `16:9` (landscape for YouTube/desktop) or `9:16` (vertical for Shorts/Reels)
- **Visual Style**: Live-action cinematic, Q-version chibi, 3D animation, anime, documentary, etc.
- **Generation Mode**: Default to **Start + End Frames** (`Frames`); offer Start-Frame-Only or Text-to-Video if speed is prioritized
- **Project Slug**: Short English `snake_case` slug (e.g., `taipei_rainy_cafe`) for filenames

### Step 2: Story and Scriptwriting

1. Write a concise **Theme Story** (3-act or Hook-Body-Climax-Resolution arc) scaled to the total duration.
2. Convert the story into a **Production Script** containing:

   - Scene heading (Location, Time of Day, Lighting)
   - Visual action and character blocking
   - Spoken dialogue (in quotes) or narration per segment, plus SFX and ambience cues
   - BGM mood, tempo (BPM), and dynamic arc notes

### Step 3: Auto-Calculate 10-Second Segments

Run the segment calculation logic (see `plan_segments.py` below) to deterministically compute timecodes, Google Flow model recommendations, and filenames:

```bash
python3 scripts/plan_segments.py --duration <TOTAL_SECONDS> --project <project_slug>
```

Segmentation rules:

- Split total duration `T` into `N = ceil(T / 10)` segments of up to 10 seconds each.
- Default to **Omni 1.2 Flash (10s)** for 10s segments and improved Chinese speech pronunciation. If `T` is not a multiple of 10, use the nearest valid clip length (`4s`, `6s`, `8s`, or `10s`) and trim in **Scenebuilder** or an external editor (**Veo 3.1** supports `4s`, `6s`, or `8s`, extendable via `Extend`).
- Present the full storyboard breakdown in a compact Markdown table (Segment, Timecode, Shot Type, Action + Dialogue Summary, Start/End/Video Filenames).
- Keep one camera move and one primary action per 10s segment to prevent subject morphing.

### Step 4: Character Turnaround Sheets (定妝照) and Cover/Ending Cards

1. **Character Costume Sheets**: Before generating scene frames, lock each recurring character's appearance (`image_gen:generate_image` or Flow Nano Banana Pro, 0 video credits). Include **front, side, and back views** on a neutral light-gray studio background, plus voice tone notes. Use these as **Ingredients** in Google Flow and `image_references` for scene frames.
2. **Cover and Ending Cards**: Generate a **Cover Image** (with title composition space) and an **Ending Card** (outro / thank-you / CTA) matching the project's visual style.

### Step 5: Start and End Frame Pairs (首尾照片)

For each segment `01..N`, generate 2 image candidates (0 video credits in Flow) at the target aspect ratio and pick the best pair:

1. **Start Frame**:
   - For a **continuous shot**, reuse Segment `i-1` End Frame as Segment `i` Start Frame.
   - For a **new cut/angle**, generate a fresh Start Frame referencing the Character Sheet (`00_char_...`) in `image_references`.
2. **End Frame**: Generate by **editing the Start Frame** (pass the Start Frame in `image_references` and prompt only the pose, expression, or camera shift) so lighting, wardrobe, and environment stay locked.
3. **Quality Check**: Inspect hands, faces, and edges before animating; motion exaggerates still-image flaws.

### Step 6: Bilingual Google Flow Motion, Speech, and BGM Prompts

For every segment, output a **Bilingual Google Flow Prompt Block**:

- **繁體中文 (參考與編修)**: Clear Chinese description of camera, motion, lighting, dialogue, and sound.
- **English (Google Flow 複製貼上用)**: Concise copy-paste prompt covering:
  - Motion delta between Start Frame and End Frame (do not re-describe static background objects)
  - Explicit camera move (`static camera`, `slow push in`, `gentle pan left`, `dolly zoom`)
  - **Embedded Dialogue/Narration**: Always place spoken lines directly inside each segment prompt in quotes (never only in a separate footer), and specify `spoken in natural Taiwanese Mandarin Chinese` when Chinese audio is needed so Flow does not default to English
  - Audio directive: SFX, ambience, plus `no music, no on-screen text` when layering a separate BGM track

**Credit-Saving Generation Strategy**:

- In Google Flow, test segments first with **Omni 1.2 Flash at 360p** (lower credit cost) to verify motion and Chinese pronunciation, then download/upscale to **720p/1080p** for final assembly.

**Background Music (BGM) and Mixing**:

- Design a full-length **instrumental-only** BGM track (`無人聲 / instrumental only`) matching duration `T`, BPM, genre, instrumentation, and emotional arc.
- Output a bilingual BGM prompt and assign its numbered filename (`90_bgm_01_...`).
- During final editing (Scenebuilder or external editor), set BGM volume to roughly **20%-30%** under dialogue and apply **fade-in / fade-out**.

### Step 7: Numbered Human-Readable English File Naming Standard

Rename all downloaded/generated assets immediately using zero-padded numeric prefixes and `snake_case` English slugs (no spaces or non-ASCII characters):

- **Character Sheets**: `00_char_<NN>_<character_slug>_turnaround.png`
- **Cover Card**: `00_cover_01_<project_slug>.png`
- **Start Frames**: `<NN>_seg<NN>_<start>s-<end>s_01_start_<scene_slug>.png`
- **End Frames**: `<NN>_seg<NN>_<start>s-<end>s_02_end_<scene_slug>.png`
- **Segment Videos**: `<NN>_seg<NN>_<start>s-<end>s_03_video_<action_slug>.mp4`
- **Background Music**: `90_bgm_01_<mood_slug>_<T>s.mp3`
- **Ending Card**: `98_ending_01_<project_slug>.png`
- **Final Assembled Video**: `99_final_<project_slug>_<T>s.mp4`

## Gotchas

- **Safety Filter Failures**: Avoid depicting realistic minors/children, real living celebrities, or graphic violence/gore in prompts, as these frequently trigger Flow generation rejections; use stylized/symbolic framing instead.
- **Silent or English-Only Clips**: Never leave dialogue out of individual segment prompts or omit language cues; always embed quoted lines with `spoken in natural Taiwanese Mandarin Chinese` inside each segment prompt.
- **Morphing / Cross-Fades**: Never generate an End Frame from scratch without referencing the Start Frame.
- **Wrong Model Selected**: Always switch Flow's prompt box from the default image model (Nano Banana Pro) to **Video -> Frames**, and select **Omni 1.2 Flash** for 10s clips and Chinese speech.
- **Audio Clash**: Always append `no music` to Flow video prompts when adding an external instrumental BGM track.

---

## 使用說明 (Usage Guide)

### 1. 適用情境

當您想用 Google Flow（Omni 1.2 Flash / Veo 3.1）製作連貫的 AI 短片，包含主題發想、故事劇本、自動每 10 秒拆段、人物三視圖定妝照、首尾照片生成影片、台灣中文對白與背景音樂時，即可呼叫本技能。

### 2. 啟動方式與建議輸入資訊

在對話中直接輸入您的需求即可啟動，建議提供以下 4 項參數（若未提供，系統會主動提供 3 組建議讓您選擇）：

1. **主題或參考內容**：例如「草木皆兵歷史故事」、「台北雨夜咖啡廳重逢」或貼上參考連結/大綱
2. **影片總長度（秒）**：例如 `30 秒`、`45 秒`、`60 秒`（系統會自動每 10 秒拆為 1 段）
3. **畫面比例**：`16:9`（橫式，適合 YouTube/簡報）或 `9:16`（直式，適合 Shorts/Reels）
4. **視覺風格**：例如「寫實電影風」、「Q 版可愛風」、「日系動漫風」

**範例指令**：

> 「幫我用 Google Flow 製作一部 40 秒、16:9 的『草木皆兵』Q 版可愛風歷史短片，需要台灣中文發音對白、人物三視圖定妝照、封面封底、首尾照片、中英文對照提示詞與背景音樂。」

### 3. 標準六步驟製作流程

1. **步驟一：確認主題、劇名與分段規劃**
   - 產出 3 組劇名建議、故事大綱、分場劇本，並自動計算每 10 秒 1 段的分鏡表與英文編號檔名。
2. **步驟二：產出人物三視圖定妝照與封面/封底**
   - 先生成角色正面/側面/背面三視圖（`00_char_...`）與封面/封底圖（`00_cover_...`、`98_ending_...`）。
   - 在 Google Flow 中生圖不扣影片點數，建議確認角色外觀滿意後再進入下一步。
3. **步驟三：生成各段首尾照片（Start & End Frames）**
   - 每段建議一次生成 2 張圖片挑選，並以「首張圖片編輯成尾張圖片」的方式確保光影與服裝連戲。
   - 下載或存檔時請依清單立即重新命名（如 `01_seg01_00s-10s_01_start_...`），避免多段素材順序混亂。
4. **步驟四：於 Google Flow 生成各段影片**
   - 將 Flow 提示框切換為 **Video -> Frames**，模型選擇 **Omni 1.2 Flash**。
   - 建議先用 **360p** 草稿模式生成以節省點數，確認動作與台灣中文發音無誤後，再下載或升級為 **720p / 1080p**。
   - 依序上傳首張（Start Frame）與尾張（End Frame）照片，並複製貼上本技能提供的 **English 提示詞**。
5. **步驟五：生成純器樂背景音樂（BGM）**
   - 複製本技能提供的 **English BGM 提示詞** 至音樂生成工具產出純器樂音軌（`90_bgm_01_...`），避免人聲與角色對白重疊。
6. **步驟六：剪輯混音與匯出**
   - 在 Scenebuilder 或剪輯軟體（如 CapCut 等）依檔名編號順序排列封面、各段影片與封底。
   - 放入 BGM 音軌，將音量調降至 **20% 到 30%** 並加上 **淡入/淡出（Fade In / Fade Out）**，匯出最終影片 `99_final_...`。

---

## 中英文對照提示詞範本 (Bilingual Prompt Guide)

### 1. 人物定妝三視圖 (Character Turnaround Sheet)

- **繁體中文**：`[角色描述：年齡、性別、髮型、五官特徵]，身穿[服裝材質與顏色細節]、[配件]，人物三視圖定妝照（正面、側面、背面），中性淺灰攝影棚背景，柔和均勻棚燈，[風格：寫實電影/Q版可愛/動漫]，無文字。`
- **English**：`[Character description: age, gender, hairstyle, facial features], wearing [outfit fabrics and colors], [accessories], character turnaround sheet showing front view, side profile, and back view, neutral light-gray studio background, soft even studio lighting, [style], no text.`

### 2. 封面與封底 (Cover & Ending Cards)

- **Cover (`00_cover_01_<project>.png`)**：Eye-catching key visual with clean negative space at top/center for the video title.
- **Ending (`98_ending_01_<project>.png`)**：Warm closing frame with clean space for "謝謝收看" or channel CTA.

### 3. 首尾照片 (Start & End Frame Pair)

- **Start Frame**：Establish composition, lighting, and character pose at the start of the segment, referencing the character turnaround sheet.
- **End Frame**：Pass the Start Frame as `image_references` and prompt ONLY the delta (pose, expression, camera distance, or lighting shift) at the end of the segment.

### 4. Google Flow 動態與台灣中文發音提示詞 (Start-to-End Video Motion & Speech)

- **繁體中文**：`[鏡頭運動：如緩慢推進/平穩左搖]，[主體從首張畫面到尾張畫面的連續動作與表情變化]，[角色開口說出：「台詞內容」，台灣中文自然發音]，[光影與環境物理細節]，[音效與環境音，若有獨立配樂則註明無背景音樂]，無畫面文字。`
- **English**：`[Camera move: e.g., Slow push in / Gentle pan left], [continuous subject action and expression transition from start frame to end frame], [character speaks in natural Taiwanese Mandarin Chinese: "dialogue line" / Taiwanese Mandarin narration: "narration line"], [consistent lighting and natural physics], [Audio: ambient sound and SFX, no music, no on-screen text].`

### 5. 純器樂背景音樂提示詞 (Instrumental BGM)

- **繁體中文**：`[曲風與情緒]，[節奏 BPM]，[主要樂器編制]，[總長度與起承轉合動態：前奏溫柔鋪陳、中段情緒推升、尾聲漸弱收束]，純器樂無人聲，適合當作影片底噪配樂。`
- **English**：`[Genre and mood], [tempo BPM], [lead and backing instruments], [duration and dynamic arc: gentle intro, emotional build, soft outro fade], instrumental only, no vocals, suitable as background underscore.`

---

## 自動分段計算腳本 (`scripts/plan_segments.py`)

```python
#!/usr/bin/env python3
"""Deterministic 10-second segment calculator and filename generator for Google Flow."""

import argparse
import json
import math
import re


FILENAME_PATTERN = re.compile(r"^[0-9]{2}_[a-z0-9_]+(?:-[0-9]{2,3}s)?[a-z0-9_]*\.(png|mp4|mp3|wav)$")


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")
    return slug or "untitled"


def recommend_flow_model(dur_s: int) -> str:
    if dur_s == 10:
        return "Omni 1.2 Flash (10s, 360p draft -> 720p/1080p)"
    valid_lengths = [4, 6, 8, 10]
    nearest = min((v for v in valid_lengths if v >= dur_s), default=10)
    if dur_s in (4, 6, 8):
        return f"Omni 1.2 Flash or Veo 3.1 ({dur_s}s, 360p draft -> 720p/1080p)"
    return f"Generate {nearest}s (Omni 1.2 Flash / Veo 3.1) and trim to {dur_s}s in editor"


def plan_segments(
    total_seconds: int,
    project_slug: str,
    segment_len: int = 10,
    characters: list[str] | None = None,
    bgm_mood: str = "cinematic_instrumental",
) -> dict:
    if total_seconds <= 0:
        raise ValueError("Total duration must be greater than 0 seconds.")
    if segment_len <= 0:
        raise ValueError("Segment length must be greater than 0 seconds.")

    project = slugify(project_slug)
    mood_slug = slugify(bgm_mood)
    num_segments = math.ceil(total_seconds / segment_len)
    time_width = 3 if total_seconds >= 100 else 2

    char_files = []
    for idx, ch in enumerate(characters or ["protagonist_main_look"], start=1):
        char_files.append(f"00_char_{idx:02d}_{slugify(ch)}_turnaround.png")

    segments = []
    for i in range(num_segments):
        seg_num = i + 1
        start_s = i * segment_len
        end_s = min((i + 1) * segment_len, total_seconds)
        dur_s = end_s - start_s
        prefix = f"{seg_num:02d}_seg{seg_num:02d}_{start_s:0{time_width}d}s-{end_s:0{time_width}d}s"
        segments.append(
            {
                "segment_index": seg_num,
                "start_sec": start_s,
                "end_sec": end_s,
                "duration_sec": dur_s,
                "recommended_model": recommend_flow_model(dur_s),
                "filenames": {
                    "start_frame": f"{prefix}_01_start_scene.png",
                    "end_frame": f"{prefix}_02_end_scene.png",
                    "video_clip": f"{prefix}_03_video_action.mp4",
                },
            }
        )

    return {
        "project_slug": project,
        "total_seconds": total_seconds,
        "segment_length_sec": segment_len,
        "total_segments": num_segments,
        "cover_filename": f"00_cover_01_{project}.png",
        "character_files": char_files,
        "bgm_filename": f"90_bgm_01_{mood_slug}_{total_seconds:0{time_width}d}s.mp3",
        "ending_filename": f"98_ending_01_{project}.png",
        "final_filename": f"99_final_{project}_{total_seconds:0{time_width}d}s.mp4",
        "segments": segments,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Plan 10s Google Flow segments and filenames.")
    parser.add_argument("--duration", type=int, required=True, help="Total video duration in seconds.")
    parser.add_argument("--project", type=str, default="flow_project", help="Human-readable English project slug.")
    parser.add_argument("--segment-len", type=int, default=10, help="Seconds per segment (default: 10).")
    parser.add_argument("--characters", nargs="*", help="Character look slugs, e.g., mina_trench_coat leo_jacket.")
    parser.add_argument("--bgm-mood", type=str, default="cinematic_instrumental", help="BGM mood slug.")
    args = parser.parse_args()
    result = plan_segments(
        total_seconds=args.duration,
        project_slug=args.project,
        segment_len=args.segment_len,
        characters=args.characters,
        bgm_mood=args.bgm_mood,
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
```
