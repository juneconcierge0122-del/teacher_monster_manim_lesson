# advcalc E112 — 第 9 章：Lie 導數

Chapter 9: Lie Derivatives

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 9 章第 6 節「Lie 導數」前半（書頁 384 中到 387）。習題 (6.6) 只說明、不證明。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e112_lie_derivatives.py`（`AdvCalcE112ZH` / `AdvCalcE112EN`），共用 `panel.py`、`fields.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[112]` / `FORMULAS_ADVCALC[112]`）
- 配音：`manim_lessons/samples/audio_e112/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:33、英文 2:33
- YouTube（私人）：中文 https://youtu.be/HQy1V5y8vpo ・ 英文 https://youtu.be/ZiQpnXg24O8

## 這一集在做什麼

(6.1)、(6.2) → (6.3) → 方向導數 → 線性 → 拉回 (6.4) → 要微分同胚 → (6.5) → (6.6) → (6.7) → 圖 9.15 的 D_X Y → D_Y X。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| f = x² + y²，剪切流，p = (1, 2) | 商 = 4 + t，走向 4 |
| 旋轉場在 (2, 1) | x、y、x²+y²、xy 的導數 −1、2、0、3 |
| 常數場 (3, 1) 與 f = xy | 商與導數差 3t = 0.3 |
| ψ = (x, y + x²) 拉回 (1, 0) | (1, −2x)，與軌跡在 t = 0 的速度相同 |
| (6.7) | 四點兩邊相同 |
| 圖 9.15 | D_X Y = (0, 1)、D_Y X = (0, −1)，商與 t 無關 |

**書上沒有的例子：** 除了圖 9.15 以外的所有例子。

**書上的印錯：** **385 頁線性規則 `D_{aX+bY}f = aD_Xf + bD_Yg` 的 g 應為 f**，畫面上有說明。(6.4) 的 `x ∈ M` 應為 `M₁`，畫面沒有提。
