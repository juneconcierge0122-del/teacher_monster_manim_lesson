# advcalc E132 — 第 11 章：形式的 Lie 導數

Chapter 11: The Lie Derivative of a Form

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 11 章第 6 節「微分形式的 Lie 導數」（書頁 452 到 457 中）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e132_interior_product.py`（`AdvCalcE132ZH` / `AdvCalcE132EN`），共用 `panel.py`、`fields.py`、`space.py`、`forms.py`、`surf.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[132]` / `FORMULAS_ADVCALC[132]`）
- 配音：`manim_lessons/samples/audio_e132/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:06、英文 2:09
- YouTube（私人）：中文 https://youtu.be/4G-GjbcM6xA ・ 英文 https://youtu.be/QQRM3mGvIkA

## 這一集在做什麼

定義 → (6.2) → 用三條規則算 → 命題 6.1 → (6.9) → 內乘的意思 → (6.12) → (6.14) → 為什麼 → 最高次 → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 流動 (x+t, y+tx+t²/2)，十個形式 | 照定義微分 = (6.14)，精確 |
| (6.2)，四對形式 | 精確 |
| ω(X, ξ)，四組 | 等於 (X⌟ω)(ξ) |
| X⌟Y⌟ 與 Y⌟X⌟ | 差一個負號；X⌟X⌟ = 0 |
| Ω = (y²+1) dx∧dy，四個向量場 | D_XΩ = d(X⌟Ω) = 散度 |

**書上沒有的例子：** 向量場 ∂/∂x + x ∂/∂y、它的流動、所有形式。

**書上的印錯：** **452 頁 d(D_X x¹) … dxᵏ 的指標應為 i₁、i_k**；**457 頁 X⌟Ω 的第一行 Ω 印成 ω**，畫面上都有說明。
