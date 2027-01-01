# advcalc E124 — 第 10 章：散度定理

Chapter 10: The Divergence Theorem

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 10 章第 6 節「散度定理」前半（書頁 419 中到 421）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e124_regular_boundary.py`（`AdvCalcE124ZH` / `AdvCalcE124EN`），共用 `panel.py`、`fields.py`、`space.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[124]` / `FORMULAS_ADVCALC[124]`）
- 配音：`manim_lessons/samples/audio_e124/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:14、英文 2:23
- YouTube（私人）：中文 https://youtu.be/dDG9a22Hzpc ・ 英文 https://youtu.be/HzGY7Um0GFc

## 這一集在做什麼

月牙 → 定義 → 拉直邊界 → 哪些集合符合 → 邊界是流形 → 往裡往外 → (6.1) → (6.2) → ε_X、(6.4) → 定理 6.1 → 一維。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 圓盤平移 t，ρ = 2+x | 多的 − 少的 = πt（誤差 < 1e-6） |
| 卡 (θ, 1−r) 與 (y, 1−r²) | v = 0 送到 0 |
| x = (3/5, 4/5) 的切向量 | 最後分量 −(x·ξ)，正負對應往裡往外 |
| ρ_X(ξ) | 等於 \|X·x\|，五個向量精確相符 |
| 3×3 矩陣 | \|det A\| = \|X³\| |
| 定理 6.1，圓盤上四組 (X, ρ) | 兩邊分別積分，都相等：2π、0、π、3π/4 |
| [1, 2] 上四個函數 | 微積分基本定理 |

**書上沒有的例子：** 圓盤、所有座標卡、集合清單、向量場和數字。

**書上的印錯：** **421 頁矩陣最後一行倒數第二個 0 應為 X^(n−1)**，畫面上有說明。419 頁與定理 6.1 只要求 ρ ∈ P（局部絕對可積、支集緊緻），但 div 需要 ρ 可微，畫面上有說明。
