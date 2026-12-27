# advcalc E121 — 第 10 章：體積密度

Chapter 10: The Volume Density

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 10 章第 4 節「Riemann 度量的體積密度」前半（書頁 411 中到 412）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e121_volume_density.py`（`AdvCalcE121ZH` / `AdvCalcE121EN`），共用 `panel.py`、`fields.py`、`space.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[121]` / `FORMULAS_ADVCALC[121]`）
- 配音：`manim_lessons/samples/audio_e121/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:11、英文 2:20
- YouTube（私人）：中文 https://youtu.be/IGoSyVFKu28 ・ 英文 https://youtu.be/qKl-jiejw1o

## 這一集在做什麼

(4.1) → 平行多面體 → 換基底 → 矩陣式 → 是密度 → 普通空間 → 斜平面 → 旋轉 → 別的度量 → 一維 → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 四對向量的 Gram 行列式 | 16、9、0、3，等於面積平方 |
| H = JᵀJ、H = JᵀGJ | 行列式 = (det J)²、5(det J)² |
| 極座標小格 | σΔrΔθ 與真正面積恰差 1/2000 |
| 半徑 3 的四分之一圓盤，四張卡 | 積分都是 9π/4 |
| a = (1,0,1)、b = (0,1,1) | 轉平後內積不變，面積 √3 |
| 上半平面 1/y² | 1/a − 1/b |
| E117 的曲線，三個參數 | 長度都是 4/3 |

**書上沒有的例子：** 所有矩陣、卡、斜平面、上半平面、曲線。習題 4.1–4.7（書頁 414–416）沒有解。

**書上的印錯：** **412 頁的矩陣式，中間矩陣有一個 `∂/∂y^j` 應為 `∂/∂x^j`**，畫面上有說明。習題 4.5（415 頁）第三項的 `∂x/∂v ∂y/∂u` 應為 `∂x/∂v ∂z/∂u`，畫面沒有提。
