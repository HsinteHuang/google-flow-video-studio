# 首尾幀實戰範例：鳳梨田大學法學院《被退件的碩士論文計劃書》（20 秒／2 段）

- **規格**：`16:9` 橫式｜寫實電影風格｜`Video → Frames`（首尾幀模式）｜**Omni Flash 1.2**
- **場景**：鳳梨田大學法學院
- **專案代號**：`pineapple_law_rejected_thesis`

---

## 1. 空景參考圖與角色定妝照

### 空景參考圖（`00_loc_01_law_college_seminar_room.png`）

- **繁體中文**：`無人的鳳梨田大學法學院研究所討論室，長條實木會議桌與整齊深色辦公椅，後方有一整排法律典籍書櫃與白板，右側玻璃門，左側落地百葉窗外隱約可見陽光下的翠綠鳳梨田校園景色，寫實照片風格，畫面裡不要有任何文字。`
- **English**：`Empty College of Law graduate seminar room at Pineapple Field University, featuring a long solid-wood conference table, neat dark office chairs, law-book shelves and a clean whiteboard in the back, glass entrance door on the right, and sunlit green pineapple-field campus scenery visible outside the left window blinds, photorealistic photo style, no text.`

### 角色 01｜指導教授陳老師（`00_char_01_advisor_chen_turnaround.png`）
> **Flow 聲音設定**：低沉男聲、語氣冷淡疏離

- **繁體中文**：`50歲台灣男性法學院教授，微灰短髮、細框眼鏡、神情冷淡、面無表情，身穿深藍色襯衫與卡其色休閒西裝外套，正面半身與三視圖定妝照，中性淡灰背景，寫實照片風格，無文字。`
- **English**：`50-year-old Taiwanese male law school professor, short salt-and-pepper hair, thin-rimmed glasses, cold, aloof, expressionless look, wearing a navy button-down shirt and khaki casual blazer, front half-body and turnaround sheet, neutral light-gray studio background, photorealistic photo style, no text.`

### 角色 02｜碩士生小琪（`00_char_02_grad_student_xiaoqi_turnaround.png`）

- **繁體中文**：`24歲台灣女性法學院碩士生，及肩微捲黑髮綁成低馬尾、細框眼鏡、熬夜疲憊且緊張的表情，身穿米色針織開襟衫內搭白T恤與深色長褲，正面半身與三視圖定妝照，中性淡灰背景，寫實照片風格，無文字。`
- **English**：`24-year-old Taiwanese female law graduate student Xiaoqi, shoulder-length wavy black hair tied in a low ponytail, thin-rimmed glasses, tired nervous expression, wearing a beige knit cardigan over a white t-shirt and dark trousers, front half-body and turnaround sheet, neutral light-gray studio background, photorealistic photo style, no text.`

### 角色 03｜林所長（`00_char_03_director_lin_turnaround.png`）
> **Flow 聲音設定**：沉穩知性女聲、語氣威嚴

- **繁體中文**：`52歲台灣女性法學研究所所長，俐落齊肩短髮、氣質幹練沉穩、眼神銳利，身穿酒紅色西裝外套與白色絲質襯衫，正面半身與三視圖定妝照，中性淡灰背景，寫實照片風格，無文字。`
- **English**：`52-year-old Taiwanese female law institute director Lin, neat shoulder-length bob hair, composed authoritative demeanor with sharp eyes, wearing a burgundy tailored blazer over a white silk blouse, front half-body and turnaround sheet, neutral light-gray studio background, photorealistic photo style, no text.`

---

## 2. 分段首尾幀（Start & End Frames）與 Google Flow 提示詞

### 段 01｜`00s–10s`｜討論室計劃書被退件（近景：建議 `360p` 8 點生成後升級 `720p`）

- **素材組合**：`00_loc_01` 空景圖 ＋ `00_char_01` 陳教授 ＋ `00_char_02` 碩士生小琪
- **檔案名稱**：
  - `01_seg01_00s-10s_01_start_proposal_review.png`
  - `01_seg01_00s-10s_02_end_push_thesis.png`
  - `01_seg01_00s-10s_03_video_advisor_rejects.mp4`

**首幀（Start Frame・0s 起點）**
- **繁體中文**：`中景，在素材裡那間鳳梨田大學法學院討論室，保持同樣的桌椅和光線，陳教授站在長桌左側神情冷淡地拿著厚厚的論文計劃書翻閱，女碩士生小琪站在長桌右側低頭緊張握緊雙手，畫面裡不要有任何文字。`
- **English**：`Medium shot inside the College of Law seminar room from the reference ingredients keeping the exact same table, chairs, bookshelves, and lighting; Professor Chen stands on the left side looking cold and detached while holding a thick bound thesis proposal, female grad student Xiaoqi stands on the right looking nervous with clasped hands, no text, no on-screen text.`

**尾幀（End Frame・10s 終點，上傳首幀編輯）**
- **繁體中文**：`沿用首幀構圖、服裝與光線，陳教授面無表情地把厚厚的論文計劃書推回桌對面停在桌上，雙手抱胸冷眼看著小琪，小琪顯得有些手足無措，畫面裡不要有任何文字。`
- **English**：`Edit start frame, keeping exact same composition, outfits, and lighting: Professor Chen has coolly pushed the thick bound thesis proposal back across the wooden table, crossing his arms and looking coldly at Xiaoqi, who looks uneasy, no text, no on-screen text.`

**Google Flow 首尾幀動態提示詞（`Video → Frames`）**
- **繁體中文**：`從首幀自然過渡到尾幀，陳教授面無表情地將碩士論文計劃書推回桌對面並雙手抱胸，兩人全程站在原地不要穿過椅子或對方，陳教授語氣冷淡說：「這種計劃書也敢交？」（台灣中文自然發音），鏡頭固定，不要切換角度，無背景音樂，無畫面文字。`
- **English**：`Smoothly transition from start frame to end frame as Professor Chen coolly slides the thick thesis proposal back across the table and crosses his arms with an aloof expression; both characters remain standing at their positions without clipping through chairs or each other. Professor Chen speaks in a cold, detached tone in natural Taiwanese Mandarin Chinese: "這種計劃書也敢交？" Static camera, do not cut or switch camera angles. Audio: quiet paper slide on wooden table, no music, no on-screen text.`

---

### 段 02｜`10s–20s`｜林所長進門追問（遠景多人：建議直接 `720p` 24 點生成）

- **素材組合**：`00_loc_01` 空景圖 ＋ `00_char_03` 林所長 ＋ `00_char_01` 陳教授 ＋ `00_char_02` 小琪（可再補 1 位同門研究生，總數不超過 5 個）
- **檔案名稱**：
  - `02_seg02_10s-20s_01_start_wide_director_entry.png`
  - `02_seg02_10s-20s_02_end_director_question.png`
  - `02_seg02_10s-20s_03_video_director_asks.mp4`

**首幀（Start Frame・10s 起點）**
- **繁體中文**：`遠景，在素材裡那間鳳梨田大學法學院討論室，保持同樣的桌椅和光線，女性的林所長剛從右側玻璃門走進來站在門邊，陳教授站在長桌左側，小琪站在長桌右側，同門研究生站在後方，畫面裡不要有任何文字。`
- **English**：`Wide shot inside the College of Law seminar room from the reference ingredients keeping the exact same table, chairs, bookshelves, and lighting; female Department Director Lin has just entered through the right glass door and stands by the entrance, Professor Chen stands on the left side of the table, Xiaoqi stands on the right, and a labmate stands in the background, no text, no on-screen text.`

**尾幀（End Frame・20s 終點，上傳首幀編輯）**
- **繁體中文**：`沿用首幀構圖、服裝與光線，林所長已走到長桌右側停下低頭看著桌上的論文計劃書，陳教授、小琪與同門研究生皆保持原地站立面向林所長，畫面裡不要有任何文字。`
- **English**：`Edit start frame, keeping exact same composition, outfits, and lighting: Director Lin has walked to the right side of the table and stopped looking at the thesis proposal; Professor Chen, Xiaoqi, and the labmate remain standing in their spots facing Director Lin, no text, no on-screen text.`

**Google Flow 首尾幀動態提示詞（`Video → Frames`）**
- **繁體中文**：`從首幀自然過渡到尾幀，林所長穩重地從門邊走向桌邊停下，所有人全程站著不要穿過椅子或他人，林所長看著大家說：「這份研究計劃誰寫的？」（台灣中文自然發音），鏡頭固定，不要切換角度，無背景音樂，無畫面文字。`
- **English**：`Smoothly transition from start frame to end frame as Director Lin walks steadily from the door to the table and stops; everyone remains standing in place without clipping through chairs or people. Director Lin asks in natural Taiwanese Mandarin Chinese: "這份研究計劃誰寫的？" Static camera, do not cut or switch camera angles. Audio: soft footsteps and quiet room ambience, no music, no on-screen text.`
