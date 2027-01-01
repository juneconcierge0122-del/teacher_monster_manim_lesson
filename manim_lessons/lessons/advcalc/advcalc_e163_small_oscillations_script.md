# advcalc E163 — 第 13 章：小振動

Chapter 13: Small Oscillations

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 13 章第 13、14 節「小振動」（書頁 551 到 558）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e163_small_oscillations.py`（`AdvCalcE163ZH` / `AdvCalcE163EN`），共用 `panel.py`、`space.py`、`mech.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[163]` / `FORMULAS_ADVCALC[163]`）
- 配音：`manim_lessons/samples/audio_e163/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 2:54、英文 2:07
- YouTube（私人）：中文 https://youtu.be/VeYl09cgE8w ・ 英文 https://youtu.be/RCbba8tl1fI

## 這一集在做什麼

平衡點 → 線性化 → (13.2) → 特徵向量 → (13.4) → 能量搬動 → 弦 → (14.1) → 泛音 → (14.2) → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 單擺與線性方程式 | 振幅越小越接近 |
| 兩個單擺的解 | 與 cos t、cos √3t 相同 |
| 弦拉長的量 | 接近 ∫u′²/2 |
| k 顆珠子的頻率 | 趨近 nπ |
| 正方形鼓面 | λ = (m² + n²)π² |

**書上沒有的例子：** 所有數字；能量在兩個單擺之間搬動；珠子；正方形鼓面。

**書上的印錯：** **(13.2) 少 1/2**；**(13.4) 的頻率應為 √λ**（557 頁同樣）；**555 頁 dt² 應為 dx²**，α 應為 π√(c/m)，畫面都有說明。553 頁弦的端點 (0,1) 應為 (1,0)，557 頁 eigenvalues 應為 eigenvectors，畫面沒有提。
