# advcalc E145 — 第 12 章：Dirichlet 問題

Chapter 12: Dirichlet's Problem

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 12 章第 9 節「Dirichlet 問題」（書頁 491 到 495 上）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e145_dirichlet_problem.py`（`AdvCalcE145ZH` / `AdvCalcE145EN`），共用 `panel.py`、`fields.py`、`space.py`、`potential.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[145]` / `FORMULAS_ADVCALC[145]`）
- 配音：`manim_lessons/samples/audio_e145/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:13、英文 1:58
- YouTube（私人）：中文 https://youtu.be/bDQfqNY75kM ・ 英文 https://youtu.be/cNoPCIwbIK8

## 這一集在做什麼

一般的區域 → 摸得到的點 → W_f → 最小上界 → 調和（兩拍）→ 函數 b → (9.3) → 定理 9.1 → 邊界條件 → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| b 在離 z 遠的地方 | 不超過 K（負的） |
| \|θ\| 沿半徑走到 p | 被 (9.3) 夾住，趨近 f(p) |
| 小圓縮小，r = 1/2 的值 | 趨近 0 |

**書上沒有的例子：** 所有數字；一維的圖；小圓縮小；平面上的線段不成問題。

**書上的印錯：** **492 頁 |w| < M 只有上界成立**，畫面有說明，證明只用到上界。**494 頁說線段也成問題，在平面上其實不成問題**，畫面有說明。
