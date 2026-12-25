# advcalc E98 — 第 8 章：變數變換（上）

Chapter 8: Change of Variables, Part One

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 8 章第 11 節「變數變換公式」前半（書頁 342 下半到 343），做到引理 11.1。345 的習題不解。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e98_change_of_variables.py`（`AdvCalcE98ZH` / `AdvCalcE98EN`），共用 `panel.py` 與 `paving.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[98]` / `FORMULAS_ADVCALC[98]`）
- 配音：`manim_lessons/samples/audio_e98/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:36、英文 2:43
- YouTube（私人）：中文 https://youtu.be/G7iF1GAwXvw ／ 英文 https://youtu.be/eaL428zTQyI

## 這一集在做什麼

線性的情形就是定理 8.1：`e_A ∘ φ = e_{φ⁻¹A}`，再靠線性與逼近推到所有有容量的函數。
彎曲的映射先改用最大座標範數（球就是立方體），均值定理給出 (11.2)；**但那個上界縮小方塊也不會變準**，
所以先套上 `L⁻¹` 抵銷線性部分，得到 (11.4)。均勻連續給出同一個 δ，加起來就是引理 11.1。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 映射 `φ = (x + y²/2, y + x²/4)` | 單位正方形上一對一，`det J = 1 − xy/2`，積分 7/8 |
| 像的面積只用邊界算 | 恰為 7/8，與積行列式互不相干 |
| 一點附近的比值 | 0.72656 → 0.81128，極限 13/16 |
| 線性情形 | 11/8 × 12/11 = 3/2；鋪砌函數兩邊都是 6 |
| (11.2) 的上界 | 3.0625 → 2.2617，停在 9/4，而真值是 7/8 |
| (11.4) 的上界 | 1.6116 → 0.8848 |
| 整塊加總 | 2.22768 → 0.94632（N = 32），一直在 7/8 之上 |

每個上確界都是仿射函數的範數，凸，所以在角點取到：表上的數是**精確值，不是取樣**。
