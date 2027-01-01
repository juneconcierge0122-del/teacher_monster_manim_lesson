# advcalc E138 — 第 12 章：Green 公式

Chapter 12: Green's Formulas

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 12 章第 2 節「Green 公式」（書頁 476 到 477）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e138_green_formulas.py`（`AdvCalcE138ZH` / `AdvCalcE138EN`），共用 `panel.py`、`fields.py`、`space.py`、`forms.py`、`potential.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[138]` / `FORMULAS_ADVCALC[138]`）
- 配音：`manim_lessons/samples/audio_e138/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:00、英文 2:02
- YouTube（私人）：中文 https://youtu.be/vNSzGJBYZ5Y ・ 英文 https://youtu.be/VDOq9j2bgjg

## 這一集在做什麼

Laplace 算子 → (2.1) → D → (2.2) → 特別的函數 → 挖掉小球 → 一般公式 → 調和的情形 → 平均值 → 不調和時 → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| (2.1)、(2.2)，單位圓盤 | 兩邊分別積分，相等 |
| 小球面上的兩個積分 | 趨近 u(0) 與 0 |
| 中間兩欄相加 | 等於 u(0) |
| 立方體的六個面 | 得到中心的值 |
| 不同半徑的平均 | 調和函數都相同 |

**書上沒有的例子：** 所有函數與區域；非調和函數的平均。

**書上的印錯：** **477 頁 ε^(n−2) 應為 ε^(2−n)**；**477 頁 S_a 的半徑印成 ε，應為 a**，畫面上有說明。同頁 (2.4) 之後 a^(n−a) 應為 a^(n−2)，畫面沒有提。
