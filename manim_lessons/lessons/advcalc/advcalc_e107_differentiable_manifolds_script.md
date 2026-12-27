# advcalc E107 — 第 9 章：微分流形

Chapter 9: Differentiable Manifolds

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 9 章第 3 節「微分流形」（書頁 369 下半到 372）。習題 3.1–3.3 不解。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e107_differentiable_manifolds.py`（`AdvCalcE107ZH` / `AdvCalcE107EN`），共用 `panel.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[107]` / `FORMULAS_ADVCALC[107]`）
- 配音：`manim_lessons/samples/audio_e107/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:37、英文 2:35
- YouTube（私人）：中文 https://youtu.be/L_g9OHb6Oi8 ・ 英文 https://youtu.be/BCWqyHZno5M

## 這一集在做什麼

等價圖冊 → 不等價的例子 → 定義 3.1 → 兩個原點 → 連續映射 → 相容的卡 → 定義 3.2 → 命題 3.1 → 命題 3.2 → 拉回 (3.1) → 拉回與加法。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 角度與投影互換 | `dy/dθ = −(1 + y²)/2`，差商驗過，從不為零 |
| 角度加倍寫成 `t = tan(θ/2)` | `t′ = 2t/(1 − t²)`，與 `tan(2 arctan t)` 相符 |
| 命題 3.1 的三段導數 | 四個 t 的乘積都等於直接微分 `(s²+1)/(2s²)`，分數恆等 |
| 加倍兩次 | 導數乘積 = `4(1+u²)/(1+t²)` |
| `(ψ∘φ)* = φ*∘ψ*` | 四點都對；反序 `ψ*∘φ*` 四點都不對 |

**書上沒有的例子：** 角度加倍映射、`x³` 座標（E105 用過，這裡改問光滑函數有哪些）、兩個原點的直線。

**書上的印錯：** 371 頁命題 3.1 證明：`(W₂,α₁) ∈ 𝒜₂` 應為 `α₂`；`β(x₁)` 應為 `β₁(x₁)`；`x ∈ W₁` 應為 `x₁`。畫面沒有提。
