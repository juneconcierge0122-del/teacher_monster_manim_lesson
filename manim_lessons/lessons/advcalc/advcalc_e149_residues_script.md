# advcalc E149 — 第 12 章：留數的計算

Chapter 12: The Calculus of Residues

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 12 章第 13 節「留數計算」習題（書頁 503 到 508）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e149_residues.py`（`AdvCalcE149ZH` / `AdvCalcE149EN`），共用 `panel.py`、`space.py`、`potential.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[149]` / `FORMULAS_ADVCALC[149]`）
- 配音：`manim_lessons/samples/audio_e149/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:01、英文 2:10
- YouTube（私人）：中文 https://youtu.be/fEZHj2Wz6_I ・ 英文 https://youtu.be/3V7TIbtjMFU

## 這一集在做什麼

z 與 z̄ → 全純 → (13.12) → (13.13) → (13.15) → (13.14) → (13.16) → 單位圓 → 實數線 → (13.20) → 整理。只說定義與結果，不解習題。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 兩個方向的導數 | 數值微分 |
| Stokes 的複數形式，兩邊 | 相同 |
| n 個點的積分公式 | 誤差 10⁻² → 10⁻¹⁵ |
| 圈住不同的點 | 留數相加 |
| 四個實數積分 | 與公式相同 |

**書上沒有的例子：** 所有函數與數字；1/(1+x⁴)。

**書上的印錯：** **505 頁 13.12 的 z 應為 z̄**；**506 頁 13.14 的 U 應為 g**；**507 頁應為 a > 1，部分分式差負號**，畫面都有說明。503 頁 μ、σ 的下標與 508 頁分子的指標也有小印錯，畫面沒有提。
