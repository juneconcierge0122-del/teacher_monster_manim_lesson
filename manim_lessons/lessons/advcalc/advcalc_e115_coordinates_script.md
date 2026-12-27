# advcalc E115 — 第 9 章：用座標計算

Chapter 9: Computing with Coordinates

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 9 章第 8 節「用座標計算」（書頁 393 中到 396）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e115_coordinates.py`（`AdvCalcE115ZH` / `AdvCalcE115EN`），共用 `panel.py`、`fields.py`、`space.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[115]` / `FORMULAS_ADVCALC[115]`）
- 配音：`manim_lessons/samples/audio_e115/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:20、英文 2:28
- YouTube（私人）：中文 https://youtu.be/exf11xjQBDk ・ 英文 https://youtu.be/muORKXIM6BQ

## 這一集在做什麼

(8.1) → (8.2) → (8.3) → (8.4)、(8.5) → (8.6) → (8.7)、(8.8) → (8.9)–(8.11) → (8.12) → 省略下標的約定 → (8.13)、(8.14) → (8.15)。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 卡 (u, v) = (x, y − x²) | 四點來回轉換相符，J = (1,0; −2x,1) |
| (8.2)，四個函數 | 兩張卡的式子在四點都同值 |
| ∂/∂u = (1, 2x)、∂/∂v = (0, 1) | 由反映射直接微分得到 |
| X = (−y, x)，f = xy | 兩張卡都得到 D_X f = x² − y² |
| 四個場配四個形式，(1, 2) | 同一張卡對角線為 1、其他為 0 |
| df 與真正的差 | 恰好差 hk |
| (8.12) | 四個形式，係數 = Jᵀ × 舊係數 |
| ψ = (s, t, st) 拉回 | 四個形式在 (2, 1) 與 Jᵀ 相符 |

**書上沒有的例子：** 第二張卡、曲面、所有數字。習題 8.1–8.7 沒有解。

**書上的印錯：** **394 頁 (8.11) 第一項分母的 `x^i` 應為 `x^1`；395 頁 (8.11′) 最後一項的 `x^j` 應為 `x^n`**，畫面上有說明。(8.7) 的 `v ∈ U` 應為 `v ∈ α(U)`，畫面沒有提。
