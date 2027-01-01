# advcalc E130 — 第 11 章：Stokes 定理

Chapter 11: Stokes' Theorem

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 11 章第 4 節「Stokes 定理」（書頁 442 下到 447）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e130_stokes.py`（`AdvCalcE130ZH` / `AdvCalcE130EN`），共用 `panel.py`、`fields.py`、`space.py`、`forms.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[130]` / `FORMULAS_ADVCALC[130]`）
- 配音：`manim_lessons/samples/audio_e130/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:03、英文 2:12
- YouTube（私人）：中文 https://youtu.be/dA5W9fLrbLQ ・ 英文 https://youtu.be/niafwtsE9uU

## 這一集在做什麼

(4.1) → 邊界的方向 → 圓環 → 定理 4.1 → n = 1、2、3 → 情況一、二 → 情況三 → 定理 4.2 → 尖點 → 散度定理 → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 換卡 (x³+x+v, v(1+x²)) 在 v = 0 | 行列式是兩個正因子的乘積 |
| (−1)ⁿ 與 det(−eₙ, e₁, …) | n = 1 到 4 都相同 |
| x dy 繞圓環 | 4π − π = 3π |
| 圓盤上四個形式 | 裡面與邊上都是 π、3π/4、0、0 |
| xy dy − y² dx 繞正方形 | 0 + 1/2 + 1 + 0 = 3/2 |
| 0 ≤ y ≤ x²，切掉 x < δ | 兩邊都是 (1 − δ³)/3 |
| X⌟Ω，四個向量場 | 兩邊都是 2π、0、π、0 |

**書上沒有的例子：** 所有形式、區域與數字；「往外的向量排第一」這個說法；尖點區域。習題 4.1–4.6（書頁 448–449 上）沒有解。

**書上的印錯：** 這一節沒有發現影響內容的印錯。
