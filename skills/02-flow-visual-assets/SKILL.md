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

## Step 1: Character Turnaround Sheets (結構 1｜人物定妝照)

Any character appearing **2 or more times** (including supporting cast) MUST have a Character Sheet before generating scene frames (`image_gen:generate_image` or Google Flow **Nano Banana Pro** — 0 video credits):

- Include **front half-body or front/side/back turnaround views** on a **neutral light-gray studio background** with soft even studio lighting (ideal for Flow **Ingredients**).
- Define an **Invariant Descriptor Block**: lock countable, specific traits (age, gender, hairstyle, facial expression, outfit fabrics/colors, accessories).
- Configure **Flow Voice & Tone Notes** (e.g., low male voice, aloof tone) for Stage 3 dialogue consistency.
- Save/rename as `00_char_<NN>_<character_slug>_turnaround.png`.
- Note Flow's **5-ingredient cap per generation** (1 location + up to 4 characters).

### Bilingual Template: Structure 1 (Character Turnaround)

- **繁體中文**：`[年紀與性別]，[髮型與五官表情]，身穿[服裝材質與顏色細節]、[配件]，人物三視圖定妝照（正面、側面、背面）或正面半身，中性淡灰背景，柔和均勻棚燈，[寫實照片風格 / Q版可愛3D風]，無文字。`
- **English**：`[Age and gender], [hairstyle and facial expression], wearing [outfit fabrics and colors], [accessories], character turnaround sheet showing front view, side profile, and back view, neutral light-gray studio background, soft even studio lighting, [photorealistic photo style / cute Q-version chibi 3D style], no text.`

## Step 2: Empty Location Reference & Cover/Ending Cards

1. **Empty Location Reference (`00_loc_<NN>_<location_slug>.png`)**: Generate an **unpeopled** location reference first to lock furniture, props, lighting, and window scenery across all shots. Always append `畫面裡不要有任何文字` / `no text`.
2. **Cover (`00_cover_01_<project_slug>.png`)**: Eye-catching key visual with clean negative space at top/center for the video title.
   - **繁體中文**：`[專案主視覺場景與核心角色]，戲劇性電影光影，上方/中央預留乾淨負空間供放置劇名標題，[風格]，高質感構圖，畫面裡不要有任何文字。`
   - **English**：`[Hero key visual of main scene and character], dramatic cinematic lighting, clean negative space at top/center for title overlay, [style], high-detail composition, no text.`
3. **Ending (`98_ending_01_<project_slug>.png`)**: Warm closing frame with clean space for "謝謝收看" or channel CTA.
   - **繁體中文**：`[溫馨收尾場景或主體背影/遠景]，柔和餘韻光線，中央/下方預留乾淨空間供放置「謝謝收看」與頻道資訊，[風格]，畫面裡不要有任何文字。`
   - **English**：`[Warm closing scene or scenic wide shot], soft lingering ambient light, clean negative space in center/lower third for "Thank You for Watching" / CTA overlay, [style], no text.`

## Step 3: Start & End Frame Pairs (結構 2｜空景＋首尾幀雙重鎖定)

For each segment `01..N`, generate **2 image candidates** (0 video credits in Flow) at the target aspect ratio and pick the best pair:

1. **Start Frame (`2A`・`<NN>_seg<NN>_<start>s-<end>s_01_start_<scene_slug>.png`)**:
   - **Continuous shot**: Reuse Segment `i-1`'s End Frame (or Flow's `Save frame` on a generated clip) as Segment `i`'s Start Frame.
   - **New cut/angle**: Combine **`00_loc_...` (empty location) + `00_char_...` (appearing characters)** in Flow **Ingredients** (total `<= 5` assets). Flow does not remember previous shot positions—explicitly state **who is in frame, where they stand/sit, and their starting posture**.
   - **繁體中文（首幀）**：`[景別：中景/近景/遠景/特寫]，在素材裡那間[地點名稱]，保持同樣的[桌椅/陳設]和光線，[角色A坐在/站在哪裡與起始動作]，[角色B站在/坐在哪裡與起始狀態]，畫面裡不要有任何文字。`
   - **English（Start Frame）**：`[Shot type: medium shot / wide shot / close-up], inside the [location name] from the reference ingredients keeping the exact same furniture and lighting, [Character A sitting/standing at position in starting pose], [Character B standing/sitting at position in starting pose], no text, no on-screen text.`
2. **End Frame (`2B`・`<NN>_seg<NN>_<start>s-<end>s_02_end_<scene_slug>.png`)**:
   - **Never generate an End Frame from scratch.** Always upload the Start Frame as reference and prompt **only the delta** (pose, expression, or prop placement) so lighting, wardrobe, and background stay locked.
   - Keep movement physically plausible within `<= 10s` and leave **room to move** in the direction of motion.
   - **繁體中文（尾幀）**：`沿用首幀構圖、服裝與光線，[角色A移動或改變後的姿勢與表情]，[角色B反應後的表情與姿勢]，[物件最後停放位置]，畫面裡不要有任何文字。`
   - **English（End Frame）**：`Edit start frame, keeping exact same composition, outfits, and lighting: [Character A's ending pose and expression], [Character B's ending reaction], [final prop placement], no text, no on-screen text.`
3. **Still-Image Quality Check**:
   - Inspect **hands, faces, and frame edges** before animating—motion exaggerates still-image flaws.

## Gotchas & Safety Rules

- **Avoid Close-Ups of Chinese Text**: Do not shoot close-ups of documents, menus, or book pages with Chinese characters; always end image prompts with `畫面裡不要有任何文字` / `no text, no on-screen text`.
- **Safety Filter Failures**: Avoid depicting realistic minors/children, real living celebrities, or graphic violence/gore; use stylized/symbolic framing instead.
- **Morphing / Cross-Fades**: Never pair an unrelated End Frame with a Start Frame; always edit from the Start Frame.
- **Aspect Ratio & Resolution Mismatch**: Generate every still image in the exact final video aspect ratio (`16:9` or `9:16`) at **at least 720p–1080p** (`1280×720` / `1920×1080` for `16:9`; `720×1280` / `1080×1920` for `9:16`). Avoid low-resolution `<720p` source frames—motion exaggerates blur and compression artifacts.
