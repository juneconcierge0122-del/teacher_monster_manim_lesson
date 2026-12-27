# advcalc E106 — 第 9 章：流形上的函數與收斂

Chapter 9: Functions and Convergence

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 9 章第 2 節「函數、收斂」（書頁 367 下半到 369 中）。習題 2.1–2.2 不解。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e106_functions_convergence.py`（`AdvCalcE106ZH` / `AdvCalcE106EN`），共用 `panel.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[106]` / `FORMULAS_ADVCALC[106]`）
- 配音：`manim_lessons/samples/audio_e106/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:32、英文 2:33
- YouTube（私人）：中文 https://youtu.be/FCDoEsr1ksw ・ 英文 https://youtu.be/5EHVb5VnXb4

## 這一集在做什麼

局部表達式 (2.1) → 球面高度的兩條公式 → 相容條件 (2.2) → 反過來黏成一個函數 → 兩種看法 → C^l 與卡無關 →
收斂 → 不能談 Cauchy 列 → 開集與限制。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 高度在兩張卡上 | `f₂(y) = f₁(y/‖y‖²)`，有理數恆等 |
| 兩張卡都寫 y² | 只有 y = 1 對得上，不是函數 |
| `z|z|` | 三張卡上一階導數都是 0，二階導數 ±2 對跳 |
| 走向赤道的點 | `‖φ₁‖` 由下、`‖φ₂‖` 由上，都到 1 |
| 走向北極的點 | `φ₁ = 2^{−k}`、`φ₂ = 2^k` |
| (0,1) 用 x 與 log x | 間隔 2^{−k−1} 對固定的 0.6931 |
| 帽子 z > c | 一張卡 `‖y‖ < R`，另一張 `‖y‖ > 1/R` |

**書上沒有的例子：** y² 的不相容、`z|z|`、開區間、帽子。

**368 頁的小印錯，畫面沒有提：** 「`φ_j(x_k) ∈ U_j`」應為 `x_k ∈ U_j`；`φ(x)` 少了下標。
