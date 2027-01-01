# advcalc E133 — 第 11 章：向量分析

Chapter 11: Vector Analysis

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 11 章附錄 I「向量分析」（書頁 457 中到 459 上）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e133_vector_analysis.py`（`AdvCalcE133ZH` / `AdvCalcE133EN`），共用 `panel.py`、`fields.py`、`space.py`、`forms.py`、`surf.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[133]` / `FORMULAS_ADVCALC[133]`）
- 配音：`manim_lessons/samples/audio_e133/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:08、英文 2:09
- YouTube（私人）：中文 https://youtu.be/p2shTs6tQSg ・ 英文 https://youtu.be/wNudxLQgWrY

## 這一集在做什麼

對應 → 梯度 → (I.1) → 向量積 → 旋度 → 面積形式 → 傳統 Stokes → 散度 → 兩條恆等式 → 為什麼是三維 → 對照表。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 星算子 | (I.1) 三式、** = 1，精確 |
| 四對向量 | *(ω₁∧ω₂) 等於向量積，且互相垂直 |
| n = (2,2,1)/3 | *n(ξ₁,ξ₂) = dV(ξ₁,ξ₂,n)，精確 |
| 圓盤、半球、圓周，四個場 | 2π、π、0、0，三者分別積分 |
| 單位球，四個場 | 4π、4π/3、4π/5、0，裡外分別積分 |

**書上沒有的例子：** 所有函數、場、曲面；n(n−1)/2 = n 只有 n = 3。

**書上的印錯：** **458 頁 curl 最後一個分量的 ∂R/∂y 應為 ∂P/∂y**，畫面上有說明。同頁 div ω = d*ω 是三次形式，要再用一次星算子才是函數，畫面上也提到。
