# advcalc E110 — 第 9 章：單參數群與向量場

Chapter 9: One-Parameter Groups

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 9 章第 5 節「流與向量場」前半（書頁 376 中到 380 中）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e110_one_parameter_groups.py`（`AdvCalcE110ZH` / `AdvCalcE110EN`），共用 `panel.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[110]` / `FORMULAS_ADVCALC[110]`）
- 配音：`manim_lessons/samples/audio_e110/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:38、英文 2:37
- YouTube（私人）：中文 https://youtu.be/Siw3Vg9h_1w ・ 英文 https://youtu.be/PRxXy01jQZA

## 這一集在做什麼

微分同胚 → 單參數群 → 例 1 平移 → 例 2 旋轉 → 例 2 剪切 → 例 3 圓 → 例 4 環面 → 生成元 → (5.2) → 黏合 → 向量場的代數。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| x + t 與 x + t² | 前者時間相加，後者四組都不等 |
| 指數級數加到 n = 10 | (0.54030, −0.84147) = (cos 1, −sin 1) |
| 圓的兩張角度卡 | t = π/2 時 θ₁ 沒有值，θ₂ = 2π |
| 環面 k = 1, 2, 5, 12, 29 | 3/2 在 k = 2 回來；√2 的差距 0.41421 → 0.01219 |
| 旋轉場 | `X_t = (1+t²)/2`、`X_s = −(1+s²)/2`，符合 (5.2) |
| `X_t = 1, t, t², t³` | 換到 s 是 `−s², −s, −1, −1/s`，最後一個不光滑 |
| 平移加旋轉 | 繞 (0,−1) 的旋轉，在該點為零 |

**書上沒有的例子：** 微分同胚的表、x + t²、環面的數字、圓上的四個場、平移加旋轉。

**書上的印錯：** **圖 9.11、9.12 與印出來的矩陣差一個轉置**：A = (0,1;−1,0) 是順時針、A = (0,1;0,0) 是水平剪切，圖畫成逆時針與上下。畫面上有說明。另外 378 頁 `φ(x, π/2)` 應為 `φ(x, t)`，379 頁 `β(U∩V)` 應為 `β(U∩W)`，畫面沒有提。
