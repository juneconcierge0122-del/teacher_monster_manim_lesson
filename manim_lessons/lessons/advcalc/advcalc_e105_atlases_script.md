# advcalc E105 — 第 9 章：座標卡與圖冊

Chapter 9: Charts and Atlases

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 9 章章首引言與第 1 節「圖冊」（書頁 363 到 367 中）。例 6 射影空間的驗證是習題，不解。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e105_atlases.py`（`AdvCalcE105ZH` / `AdvCalcE105EN`），共用 `panel.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[105]` / `FORMULAS_ADVCALC[105]`）
- 配音：`manim_lessons/samples/audio_e105/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:35、英文 2:35
- YouTube（私人）：中文 https://youtu.be/Mr3JM8Kynik ・ 英文 https://youtu.be/isWziByB4oc

## 這一集在做什麼

為什麼一張卡不夠 → 座標卡、圖冊、A1、A2 → 例 2 球極投影與轉換函數 `y/‖y‖²` → 例 3 圓上的角度 →
例 4 乘積 → 例 5 子流形 → 例 6 射影空間（只給定義）。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| `T = pV` 的兩個狀態 | 中點 (7/4, 2, 7/2) 對 (3/2, 2, 3) |
| 球面上四個有理點 | φ₁、φ₂ 都是分數，`φ₂ = φ₁/‖φ₁‖²` 恆等 |
| 轉換函數的行列式 | 差分 = `−1/‖y‖⁴`；做兩次回到原點 |
| x 與 x³ | ∛h / h = 4、16、64、256 |
| 圓弧 | 畢氏三元組，兩個座標互為 `√(1 − x²)` |

**書上沒有的例子：** 氣體的中點、行列式、x 與 x³ 不相容、圓弧上的點。

**一處印錯，畫面沒有提：** 366 頁例 4 的 `U_i × V_j` 應為 `U_i × W_j`。
