---
name: 02-flow-visual-assets
description: Stage 2 of Google Flow Video Studio: generating character turnaround sheets (人物三視圖定妝照), cover & ending cards (封面/封底), and matched start & end frame pairs (首尾照片) using Nano Banana Pro / image_gen. Enforces character consistency (Invariant Descriptor Blocks, Ingredients), start-to-end frame editing, still-image QA, and Google Flow safety compliance.
allowed-tools: image_gen write_to_file
---

# Flow Visual Assets (視覺資產：定妝照、封面封底與首尾照片)

Generate consistent character references, cover/ending cards, and matched start/end keyframes before spending video credits in Google Flow.

## When to Use

- User needs character turnaround sheets ("定妝照") to lock appearance across segments
- User needs a cover card (`00_cover_...`) and ending card (`98_ending_...`)
- User needs start and end frame pairs (`01_start_...` / `02_end_...`) for Google Flow **Frames** mode

## Step 1: Character Turnaround Sheets (人物定妝三視圖)

Before generating scene frames, lock each recurring character's appearance (`image_gen:generate_image` or Google Flow **Nano Banana Pro** — 0 video credits):

- Include **front, side profile, and back views** on a **neutral light-gray studio background** with soft even studio lighting (ideal for Flow **Ingredients**).
- Define an **Invariant Descriptor Block**: lock countable, specific traits (age, hairstyle, facial features, outfit fabrics/colors, accessories) and paste word-for-word into scene prompts.
- Include **voice tone notes** for Stage 3 dialogue consistency.
- Save/rename as `00_char_<NN>_<character_slug>_turnaround.png`.
- Note Flow's **5-person cap per shot** and up to **14 reference slots** when budgeting cast.

### Bilingual Prompt Template: Character Turnaround

- **繁體中文**：`[角色描述：年齡、性別、髮型、五官特徵]，身穿[服裝材質與顏色細節]、[配件]，人物三視圖定妝照（正面、側面、背面），中性淺灰攝影棚背景，柔和均勻棚燈，[風格：寫實電影/Q版可愛/動漫]，無文字。`
- **English**：`[Character description: age, gender, hairstyle, facial features], wearing [outfit fabrics and colors], [accessories], character turnaround sheet showing front view, side profile, and back view, neutral light-gray studio background, soft even studio lighting, [style], no text.`

## Step 2: Cover & Ending Cards (封面與封底)

Match the project's target aspect ratio (`16:9` or `9:16`) and visual style:

- **Cover (`00_cover_01_<project_slug>.png`)**: Eye-catching key visual with clean negative space at top/center for the video title.
  - **繁體中文**：`[專案主視覺場景與核心角色]，戲劇性電影光影，上方/中央預留乾淨負空間供放置劇名標題，[風格]，高質感構圖，無文字。`
  - **English**：`[Hero key visual of main scene and character], dramatic cinematic lighting, clean negative space at top/center for title overlay, [style], high-detail composition, no text.`
- **Ending (`98_ending_01_<project_slug>.png`)**: Warm closing frame with clean space for "謝謝收看" or channel CTA.
  - **繁體中文**：`[溫馨收尾場景或主體背影/遠景]，柔和餘韻光線，中央/下方預留乾淨空間供放置「謝謝收看」與頻道資訊，[風格]，無文字。`
  - **English**：`[Warm closing scene or scenic wide shot], soft lingering ambient light, clean negative space in center/lower third for "Thank You for Watching" / CTA overlay, [style], no text.`

## Step 3: Start & End Frame Pairs (首尾照片)

For each segment `01..N`, generate **2 image candidates** (0 video credits in Flow) at the target aspect ratio and pick the best pair:

1. **Start Frame (`<NN>_seg<NN>_<start>s-<end>s_01_start_<scene_slug>.png`)**:
   - **Continuous shot**: Reuse Segment `i-1`'s End Frame (or Flow's `Save frame` on a generated clip) as Segment `i`'s Start Frame.
   - **New cut/angle**: Generate a fresh Start Frame referencing the Character Sheet (`00_char_...`) in `image_references` / Flow Ingredients (`@CharacterName`) plus the **Invariant Descriptor Block**.
   - **English Template**：`[Shot type], [Invariant Descriptor Block], [starting pose and expression], [location, lighting, time of day], [style], exact [16:9 / 9:16] framing, no text.`
2. **End Frame (`<NN>_seg<NN>_<start>s-<end>s_02_end_<scene_slug>.png`)**:
   - **Never generate an End Frame from scratch.** Always pass the Start Frame as `image_references` and prompt **only the delta** (pose, expression, or camera distance shift) so lighting, wardrobe, and environment stay locked.
   - Keep movement between Start and End Frames physically plausible within `<= 10s` (no teleporting across locations).
   - Leave **room to move** in the direction of motion.
   - **English Template**：`Edit the reference start frame: keep exact same character, wardrobe, lighting, and background; only change [specific pose / expression / camera distance delta at end of segment], no text.`
3. **Still-Image Quality Check**:
   - Inspect **hands, faces, and frame edges** before animating—motion exaggerates still-image flaws.

## Gotchas & Safety Rules

- **Safety Filter Failures**: Avoid depicting realistic minors/children, real living celebrities, or graphic violence/gore; use stylized/symbolic framing instead.
- **Morphing / Cross-Fades**: Never pair an unrelated End Frame with a Start Frame; always edit from the Start Frame.
- **Aspect Ratio & Resolution Mismatch**: Generate every still image in the exact final video aspect ratio (`16:9` or `9:16`) at **at least 720p–1080p** (`1280×720` / `1920×1080` for `16:9`; `720×1280` / `1080×1920` for `9:16`). Avoid low-resolution `<720p` source frames—motion exaggerates blur and compression artifacts.
