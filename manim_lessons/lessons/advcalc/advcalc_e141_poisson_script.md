# advcalc E141 — 第 12 章：Poisson 積分公式

Chapter 12: The Poisson Integral Formula

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 12 章第 5 節「Poisson 積分公式」（書頁 482 到 485 上）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e141_poisson.py`（`AdvCalcE141ZH` / `AdvCalcE141EN`），共用 `panel.py`、`fields.py`、`space.py`、`forms.py`、`potential.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[141]` / `FORMULAS_ADVCALC[141]`）
- 配音：`manim_lessons/samples/audio_e141/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 2:57、英文 2:03
- YouTube（私人）：中文 https://youtu.be/1VHo3gf8600 ・ 英文 https://youtu.be/6FN2qJBxVGM

## 這一集在做什麼

反演 → (5.2) → (5.1) → *dG → (5.3) → (5.4) → 證明 (a) → 證明 (b) → f 有跳躍 → 定理 5.1 → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| ‖y−x′‖ / ‖y−x‖ | 都是 R/‖x‖ |
| G 沿半徑走到球面 | 趨近 0 |
| ∂G/∂n，三個點 | 數值微分 = 公式 |
| (5.3)，四個函數 | 積分等於 u(x) |
| I₁、I₂ | 都趨近 0 |

**書上沒有的例子：** 所有函數與數字；上半圓 1、下半圓 −1 的例子。

**書上的印錯：** **484 頁最後一式漏了次方 n**，畫面上有說明。482 頁 (5.1) 的 K 少負號（上一集畫面已說明）；483 頁「由 (4.4)」應為 (4.3)；482 頁註腳 n = 2 的 G 漏了 1/2π，這兩處畫面沒有提。
