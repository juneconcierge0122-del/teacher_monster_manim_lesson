# advcalc E113 — 第 9 章：Lie 括號

Chapter 9: The Lie Bracket

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 9 章第 6 節「Lie 導數」後半（書頁 387 下到 390 中）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e113_lie_bracket.py`（`AdvCalcE113ZH` / `AdvCalcE113EN`），共用 `panel.py`、`fields.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[113]` / `FORMULAS_ADVCALC[113]`）
- 配音：`manim_lessons/samples/audio_e113/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:41、英文 2:39
- YouTube（私人）：中文 https://youtu.be/GnqlBLODcWA ・ 英文 https://youtu.be/VgPwRUuD9vE

## 這一集在做什麼

(6.9) → 微分 A⁻¹z → (6.10) → 反對稱 (6.11) → 小圈的缺口 → 例 1、2 → 例 3 (6.12) → (6.13) → 線性與函數係數 → (6.14) → Jacobi (6.15)、(6.16)。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| X = (y, 0)、Y = (0, x)，p = (2, 1) | 商 = (−2 − t, 1)，乘上 A 之後恆為 (−2, 1) |
| (6.10) | 括號 = (−x, y) |
| 小圈的缺口除以 t² | t = 1/100 時與括號差 < 0.03 |
| 例 2 | 四個 w 都是 −Aw，與點無關 |
| 例 3 | (BA − AB)v = (−x, y) |
| (6.13) | 五個函數都相符 |
| (6.14)，ψ = (x, y + x²) | 兩邊都是 (−x, y + 3x²) |
| Jacobi，Z = (1, xy)，p = (1, 2) | (0, 4) + (1, −6) + (−1, 2) = 0 |

**書上沒有的例子：** 全集共用的一對場、小圈的缺口、`[X, fY]` 的規則、所有數字。

**書上的印錯：** **389 頁推導 (6.13) 的第二行，`− D_Y((φ_t^*f − f)/t)` 的負號應為正號**，畫面上有說明。
