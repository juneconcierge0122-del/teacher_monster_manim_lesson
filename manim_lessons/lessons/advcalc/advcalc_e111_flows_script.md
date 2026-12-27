# advcalc E111 — 第 9 章：流與積分曲線

Chapter 9: Flows and Integral Curves

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 9 章第 5 節「流與向量場」後半（書頁 380 中到 384 中）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e111_flows.py`（`AdvCalcE111ZH` / `AdvCalcE111EN`），共用 `panel.py`、`fields.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[111]` / `FORMULAS_ADVCALC[111]`）
- 配音：`manim_lessons/samples/audio_e111/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:37、英文 2:31
- YouTube（私人）：中文 https://youtu.be/YI6ONRHtHKc ・ 英文 https://youtu.be/o4F3CQMw0hE

## 這一集在做什麼

挖洞的平面 → (1, −y²) → 定義 5.1 → 時間相加 → 沒有共同的時間 → 命題 5.1 在卡上 → 積分曲線 → 引理 5.1 → 證明與 Hausdorff → 往後接 → 流是光滑的。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 挖掉單位圓盤，從 (−2, y) 出發 | 離開時間 1、6/5、7/5、2，y = 5/4 不會碰到 |
| y′ = −y² | 解的差商 + y² < 1e-6；y₀ = −1 在 t = 9/10 已到 −10 |
| I_y 的端點 | 端點上解不存在，往內 1/1000 就存在 |
| 時間相加 | 三組兩邊相同；1、−2、2 左邊沒有、右邊是 1 |
| 逐次逼近到 n = 4 | 0.66810，與 2/3 的差每次變小 |
| 每次走剩下時間的一半 | x_i = −2^i，s_i < 1 |

**書上沒有的例子：** 所有數字；開區間 (0,1)、逐次逼近、圓的兩張卡、`y′ = 3y^(2/3)`、兩個原點的直線、每次走一半。

**書上的印錯：** 383 頁 `x₂ = φ_x(s₁)` 應為 `x₁`；`α( )` 漏了 `x`；`M × I` 應為 `M × ℝ`；引用 (5.4) 處應為 (5.7)。畫面沒有提。
