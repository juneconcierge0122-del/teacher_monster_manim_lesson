# advcalc E103 — 第 8 章：Fourier 變換

Chapter 8: The Fourier Transform

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 8 章第 14 節前半（書頁 355 下半到 360 上半，到 (14.3) 為止）。整節是習題，只講定義、結果與例子，不寫證明。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e103_fourier_transform.py`（`AdvCalcE103ZH` / `AdvCalcE103EN`），共用 `panel.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[103]` / `FORMULAS_ADVCALC[103]`）
- 配音：`manim_lessons/samples/audio_e103/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:30、英文 2:35
- YouTube（私人）：中文 https://youtu.be/tnysJbmFaKo ・ 英文 https://youtu.be/xaZKAglY1qM

## 這一集在做什麼

速降函數 𝒮 → 變換的定義與兩個立即的性質 → 微分與乘法互換、平移變成相位 → 鐘形曲線不變 →
反演公式 (14.2)，常數來自 `∫ sin x / x = π/2` → 摺積變乘法 → Plancherel (14.3)。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| `n(x) cos 3x` 的變換 | 在 ξ = ±3 有峰 1.25331 |
| `(1 + x) n(x)` | 實部、虛部分開積，大小都在 `∫|f| = 2.92431` 之下 |
| 微分、平移 | 兩邊各自照定義積分，相同 |
| 只加到頻率 R | f(0)：0.15865（R = 2）→ 0.99865（R = 6）→ 1 |
| `∫₀^X sin x / x` | X = 1000π 時 1.57048，走向 π/2 |
| 摺積 | 頻率 6 的波紋只剩 1.1% |
| 四個函數的平方積分 | 兩邊分開算，五位相同 |

**符號：** n 在書頁 356 是 `exp(−‖x‖²)`，357 頁起改成 `exp(−x²/2)`；本集第 2 拍用前者，其餘用後者。
例子都是自己取的。
