# advcalc E114 — 第 9 章：線性微分形式

Chapter 9: Linear Differential Forms

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 9 章第 7 節「線性微分形式」（書頁 390 中到 393 中）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e114_linear_forms.py`（`AdvCalcE114ZH` / `AdvCalcE114EN`），共用 `panel.py`、`fields.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[114]` / `FORMULAS_ADVCALC[114]`）
- 配音：`manim_lessons/samples/audio_e114/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:37、英文 2:33
- YouTube（私人）：中文 https://youtu.be/qaX1l-NRisc ・ 英文 https://youtu.be/v0yrhbTUjCw

## 這一集在做什麼

餘切空間 → (7.2) → df → 微分形式 → (7.4) → 拉回 (7.5) → 不需要反映射 → (7.10) → 沿著流微分 → (7.11)、(7.12) → (7.13)。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 換卡 J = (2,1; 0,1) | 四個向量配出來的數，兩張卡相同 |
| f = xy 在 (2, 1) | df = (1, 2)，t = 1/100 的差商差 ≤ 0.02 |
| 混合偏導數 | (y, x)、(2x, 1) 相等；(0, x)、(−y, x) 不等 |
| dθ 在 u = tan(θ/2)、v = 1/u | 2/(1+u²) 與 −2/(1+v²)，符合 (7.4) |
| 平方映射拉回 | ⟨ξ, ψ*ω⟩ = ⟨ψ_*ξ, ω⟩，四個形式 |
| (7.10)，極座標 r = 5、cos θ = 3/5 | 三個函數兩邊相同 |
| (7.11)、(7.12) | 四個形式都與極限相同 |

**書上沒有的例子：** 所有數值例子、混合偏導數的檢查、圓上的角度、比較表。

**書上的印錯：** 393 頁 (7.12) 上方的 `d(D_Xφ)` 應為 `d(D_Xg)`，畫面上有說明。391 頁 `(U, α) ∈ M` 應為 `∈ 𝒜`，畫面沒有提。
