# advcalc E101 — 第 8 章：三個立體

Chapter 8: Three Solids

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 8 章第 12 節的三個例題（書頁 347 到 349 上）。349–350 的習題 12.1–12.12 不解。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e101_three_solids.py`（`AdvCalcE101ZH` / `AdvCalcE101EN`），共用 `panel.py` 與 `paving.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[101]` / `FORMULAS_ADVCALC[101]`）
- 配音：`manim_lessons/samples/audio_e101/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:26、英文 2:42
- YouTube（私人）：中文 https://youtu.be/5KPMXK9sj0g ・ 英文 https://youtu.be/10p0DyLQHRc

## 這一集在做什麼

三個例題都是「換變數 → 逐次積分」，每一題另外用一條不相干的路再算一次。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 例 1，頂角 90° | 三個積分相乘 4.29404；圓錐加球冠 4.90747 − 0.61343，相同 |
| 例 1，頂角 360° | 28π/3，就是整個球殼 |
| 例 2 | `π(5a − 1)/12 = 0.54721`，`a = (√5 − 1)/2`；水平切片 0.24721 + 0.30000 |
| 例 3，`f = 1 + z²/2` | `∫f² = 83/30`；圓盤 2.74726 – 2.78632（N = 128） |

**兩處印錯，畫面上有說明：**
- 例 2 外層積分印成 `∫_A`，應為 `∫_B`。
- 例 3 的立體印成 `x² + y² ≤ f(z)`，應為 `f(z)²`；書上下一行 `r ≤ f(z)` 與答案都是照平方算的。

例 2 的最後一條積分書上沒有算完，本集補上。`r² sin θ` 照書上引用（習題 11.4），沒有推導。
