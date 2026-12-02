# Google Flow Video Studio

End-to-end modular AI video production skills for **Google Flow** (**Omni Flash 1.2**, **Veo 3.1 Lite**, and **Nano Banana Pro**).

---

## 🤖 For AI Agents（給 AI Agent 讀取）

### 1. Entrypoint & Skill Routing

Start by reading the lightweight master index:
- **Master Index**: `skills/00-google-flow-video-studio/SKILL.md`

Load sub-skills according to the user's request:
- **Full end-to-end production**: Execute `01` → `02` → `03` → `04` sequentially. Confirm parameters and the segment plan in Stage 1 before generating visual assets or video prompts.
- **Single-stage task**: Load only the matching sub-skill:
  1. `skills/01-flow-preproduction-planner/SKILL.md` — Topic/title proposals, 6 project parameters, 3-act story, production script, 10s auto-segmentation, storyboard table, filename standard.
  2. `skills/02-flow-visual-assets/SKILL.md` — Character turnaround sheets (`00_char_...`), cover/ending cards (`00_cover_...`, `98_ending_...`), matched start/end frame pairs (`01_start_...`, `02_end_...`), still-image QA.
  3. `skills/03-flow-motion-and-speech/SKILL.md` — Bilingual Google Flow motion-delta prompts, embedded Taiwanese Mandarin speech, `360p` draft → `720p/1080p` credit-saving strategy.
  4. `skills/04-flow-bgm-and-post/SKILL.md` — Full-length instrumental-only BGM prompts (`90_bgm_...`), Scenebuilder sequencing, external editor mixing (`20%–30%` BGM ducking + fades) → `99_final_...`.

### 2. Deterministic Segmentation Script

When executing Stage 1, run:
```bash
python3 skills/01-flow-preproduction-planner/scripts/plan_segments.py \
  --duration <TOTAL_SECONDS> \
  --project <project_slug> \
  --locations <loc_slugs...> \
  --characters <char_slugs...> \
  --bgm-mood <mood_slug>
```
If the runtime environment does not support executing Python, compute segments deterministically in-context using the rules in `skills/01-flow-preproduction-planner/SKILL.md` (`N = ceil(T / 10)`).

### 3. Non-Negotiable Google Flow Rules

- **Default Model Switch**: Flow's prompt box opens on **Nano Banana Pro** (image). Always instruct switching to **Video → Frames** (or **Ingredients**).
- **Video Model Selection**: Prefer **Omni Flash 1.2** (`3s–10s`, Taiwanese Mandarin speech, `360p` draft at 8 credits vs `720p` at 24 credits, Ingredients at any length; **Omni Extend** up to `15s` is manual and requires Google AI Plus/Pro/Ultra) or **Veo 3.1 Lite** (`4s/6s/8s`, `Extend` on `8s` clips; Ingredients mode is `8s` only). *Veo 3.1 Fast/Quality and Omni Flash 1.1 retire Dec 5, 2026.*
- **Empty Location + Start/End Frame Dual-Lock**: Generate an unpeopled location reference (`00_loc_...`) + turnaround sheets (`00_char_...` for characters appearing `>= 2` times; max 5 Ingredients per shot). Always edit End Frames from Start Frames—never generate from scratch.
- **Position, Anti-Clipping & Camera Lock**: Flow does not remember character positions across shots. Every Start/End/Video prompt must state who is where (standing/sitting), include anti-clipping cues (`without clipping through chairs or people`), and lock camera (`Static camera, do not cut or switch camera angles`).
- **Taiwanese Mandarin Speech**: Embed quoted dialogue directly in every segment prompt with `spoken in natural Taiwanese Mandarin Chinese`, paced at **<= 15 Traditional Chinese characters per 10s** (`說：「...」`).
- **Audio & Text Hygiene**: Avoid close-ups of Chinese text and end image prompts with `no text, no on-screen text`. Append `no music, no on-screen text` to Flow video prompts; enforce `instrumental only, no vocals` on BGM prompts.
- **Naming Standard**: Zero-padded `snake_case` English filenames (`00_loc_...`, `00_char_...`, `00_cover_...`, `NN_segNN_...`, `90_bgm_...`, `98_ending_...`, `99_final_...`).
- **Tiered Resolution & Download Wait**: Keep stills `>= 1280×720` / `1920×1080` (`16:9`) or `720×1280` / `1080×1920` (`9:16`). Close-ups draft at `360p` (8 credits) then download `720p` (wait 20s–2m without switching clips); wide/crowd shots generate directly at `720p` (24 credits).
- **Safety & SynthID Disclosure**: Never depict realistic minors/children, real living celebrities, or graphic violence/gore. Disclose SynthID AI-generated content when uploading to YouTube/social platforms.
- **Worked Example**: See [worked_example_pineapple_law.md](skills/00-google-flow-video-studio/references/worked_example_pineapple_law.md).

---

## 👤 For Humans（給人類讀取）

### 專案簡介

這是一套專為 **Google Flow（Omni Flash 1.2 / Veo 3.1 Lite / Nano Banana Pro）** 打造的 AI 短片製作技能庫。從主題發想、劇本與 10 秒自動分段、人物三視圖定妝照、首尾連戲關鍵影格、台灣中文發音提示詞，到純器樂配樂與剪輯混音，提供完整的繁體中文／英文雙語工作流。

原本的單體版技能檔 [google_flow_video_studio_skill.md](google_flow_video_studio_skill.md) 完整保留於根目錄供參考；拆解後的模組化版本位於 `skills/` 目錄下。

### 目錄結構

```text
google-flow-video-studio/
├── README.md                                  # 本說明文件
├── google_flow_video_studio_skill.md          # 原始單體版 Skill（保留參考）
└── skills/
    ├── 00-google-flow-video-studio/           # 總索引與流程路由
    │   └── SKILL.md
    ├── 01-flow-preproduction-planner/         # Stage 1：企劃、劇本、10 秒分段與檔名規劃
    │   ├── SKILL.md
    │   └── scripts/
    │       └── plan_segments.py
    ├── 02-flow-visual-assets/                 # Stage 2：定妝照、封面封底與首尾照片
    │   └── SKILL.md
    ├── 03-flow-motion-and-speech/             # Stage 3：Flow 動態運鏡與台灣中文發音提示詞
    │   └── SKILL.md
    └── 04-flow-bgm-and-post/                  # Stage 4：純器樂 BGM 與 Scenebuilder/剪輯混音
        └── SKILL.md
```

### 四階段製作流程

1. **01 前期企劃與分段**：確認片長、比例（`16:9` / `9:16`）與風格，寫出故事與分場劇本，並自動每 10 秒拆段與產生標準英文編號檔名。
2. **02 視覺資產生成**：先用生圖模式（0 影片點數）產出人物三視圖定妝照、封面／封底，以及「首張編輯成尾張」的連戲首尾照片。
3. **03 動態與台灣中文發音**：切換至 Google Flow 的 **Video → Frames**（選 **Omni Flash 1.2**），先以 **360p** 草稿測試動作與台灣中文發音，確認後再升級 **720p / 1080p**。
4. **04 配樂與剪輯混音**：生成純器樂 BGM（無人聲），先在 **Scenebuilder** 串接修剪各段影片，再到 CapCut 等剪輯軟體加入封面、封底與 BGM（音量調降至 **20%–30%** 並加淡入／淡出）匯出成品。

### 快速開始（範例指令）

你可以直接對 AI 這樣下指令啟動全流程：

> 「幫我用 Google Flow 製作一部 40 秒、16:9 的『阿嬤的古早味灶腳』日系溫馨手繪動漫風短片，需要台灣中文發音對白、人物三視圖定妝照、封面封底、首尾照片、中英文對照提示詞與背景音樂。」

如果只需要單一階段（例如只要拆 10 秒分段、或只要寫 Flow 動態提示詞），也可以只載入 `skills/01-...` 到 `skills/04-...` 中對應的資料夾。

### 參考來源（References）

- https://youtu.be/jtyfflboFOA
- https://youtu.be/V5zjij60emQ
