# advcalc E100 — 第 8 章：逐次積分

Chapter 8: Successive Integration

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 8 章第 12 節「逐次積分」前半（書頁 346 到 347 上）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e100_successive_integration.py`（`AdvCalcE100ZH` / `AdvCalcE100EN`），共用 `panel.py` 與 `paving.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[100]` / `FORMULAS_ADVCALC[100]`）
- 配音：`manim_lessons/samples/audio_e100/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:27、英文 2:36
- YouTube（私人）：中文 https://youtu.be/-d0bzCdrS5o ・ 英文 https://youtu.be/FicyKtbFslU

## 這一集在做什麼

定義 12.1（相對於分解 `ℝⁿ = ℝᵏ × ℝˡ` 有容量）→ 這一類滿足 ℱ1–ℱ3，逐次積分滿足 ∫1–∫4 →
由唯一性得到 (12.1)，兩個方向都能切時順序無關 → 一路拆到 (12.2)。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| `x² ≤ y ≤ x` 的面積 | 兩個方向都是 1/6 |
| 同一區域上的 `xy` | 兩個方向都是 1/24；二維格子 0.040553 – 0.042744（r = 9） |
| 有容量但不能切片的函數 | `f(p/q, y) = 1/q`（y 有理）：寬 `1/N³` 的細條總和 → 0，但有理數的外容量是 1 |
| `exp(y²)` 在 `x ≤ y ≤ 1` | 兩個順序都走向 `(e − 1)/2 = 0.85914` |
| 角落四面體 | 小立方體 0.15894 < 1/6 < 0.17456（N = 64） |

**書上沒有的例子**：只壞在一條線上的函數、不能切片的函數、`exp(y²)`、四面體。
