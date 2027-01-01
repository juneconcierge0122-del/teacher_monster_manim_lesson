# advcalc E146 — 第 12 章：邊界附近的樣子

Chapter 12: Behavior near the Boundary

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 12 章第 10 節「邊界附近的行為」（書頁 495 到 499 上）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e146_boundary_behavior.py`（`AdvCalcE146ZH` / `AdvCalcE146EN`），共用 `panel.py`、`fields.py`、`space.py`、`potential.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[146]` / `FORMULAS_ADVCALC[146]`）
- 配音：`manim_lessons/samples/audio_e146/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:06、英文 2:00
- YouTube（私人）：中文 https://youtu.be/jYMerxGqX4w ・ 英文 https://youtu.be/OXfSZo-ASNI

## 這一集在做什麼

問題 → 有角 → 放平 → 裡外兩個球 → (10.2) → (10.4) → (10.5) → (10.6) → (10.7) → f 的條件 → Green 函數。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 有角的區域，沿射線 | 導數發散 |
| 圓盤的 φ | 不超過 C 乘距離平方 |
| \|u\| 與 A\|b\| | 被蓋住 |
| 法向導數，公式與直接微分 | 相同 |
| f 只有一階連續導數 | 法向導數慢慢發散 |

**書上沒有的例子：** 有角的例子、所有數字、Σ cos kt /(k² ln k) 的反例。

**書上的印錯：** **497 頁 (10.6) 第二項漏因子 −n**；**498 頁 (10.7) 的係數應為 +2/A**；**定理 10.1 與 (10.2) 需要 f 有二階導數**。三處畫面上都有說明。
