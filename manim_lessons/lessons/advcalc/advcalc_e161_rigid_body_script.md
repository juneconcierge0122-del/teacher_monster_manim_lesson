# advcalc E161 — 第 13 章：剛體運動

Chapter 13: Rigid-Body Motion

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 13 章第 12 節「剛體運動」前半（書頁 544 到 547）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e161_rigid_body.py`（`AdvCalcE161ZH` / `AdvCalcE161EN`），共用 `panel.py`、`space.py`、`mech.py`、`rigid.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[161]` / `FORMULAS_ADVCALC[161]`）
- 配音：`manim_lessons/samples/audio_e161/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 2:58、英文 2:08
- YouTube（私人）：中文 https://youtu.be/q43Lg39eP_s ・ 英文 https://youtu.be/v1_-_lHDQGI

## 這一集在做什麼

固定一點 → 兩種觀點 → 轉軸 → (12.1) → (12.2) → 慣性張量 → (12.4) → 守恆 → 規則進動 → 中間軸 → 陀螺。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 速度與 a × p | 相同 |
| 四次小旋轉與 BA − AB | 差一個負號 |
| 動能，三種算法 | 相同 |
| 不受力 | 動能與空間的角動量不變 |
| 對稱剛體 | 與 cos、sin 相同 |

**書上沒有的例子：** 六個質點、所有數字、中間軸不穩定。

**書上的印錯：** **(12.4) 的位能項應為 −⟨E₂₃, dU⟩ 等**，畫面有說明；(12.3) 最後一項也有同樣的印錯。
