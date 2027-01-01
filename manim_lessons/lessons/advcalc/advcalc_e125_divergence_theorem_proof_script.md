# advcalc E125 — 第 10 章：散度定理的證明

Chapter 10: Proving the Divergence Theorem

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 10 章第 6 節「散度定理」後半（書頁 422 到 424 中）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e125_divergence_theorem_proof.py`（`AdvCalcE125ZH` / `AdvCalcE125EN`），共用 `panel.py`、`fields.py`、`space.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[125]` / `FORMULAS_ADVCALC[125]`）
- 配音：`manim_lessons/samples/audio_e125/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:14、英文 2:26
- YouTube（私人）：中文 https://youtu.be/zsk92V16OZA ・ 英文 https://youtu.be/UZwg2mbikJY

## 這一集在做什麼

切開 → 情況一、二 → 逐次積分 → 情況三 → 最後一個方向 → 與 (6.2)、(6.4) 比較 → 加起來 → dS 與 n → (6.5) → (6.6) → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| h = (1−x²)² | ∫h′ 從 −1 到 b 等於 h(b)，到 1 為 0 |
| 三條橫線 | 升的與降的相同 |
| 半個方塊 | 只有底邊不為 0；∫∂g/∂v² = −g(v¹, 0) |
| 圓盤上三塊，X = (1, 0) | 兩邊都是 π/2、0、−π/2 |
| n = (0, 4/5, 3/5)，四對切向量 | dS = dV(·, ·, n)，精確 |
| 四個 X | dV_X = \|(X, n)\| dS，精確 |
| 橢圓、圓環 | 兩邊都是 2π、6π、0、0 |

**書上沒有的例子：** 小山函數、三塊的切法（只示範相加）、球面上的點、橢圓、圓環。

**書上的印錯：** **422 頁逐次積分的式子多印了 dxⁱ**，畫面上有說明。
