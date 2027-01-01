# advcalc E126 — 第 10 章：有稜有角的區域

Chapter 10: Domains with Corners

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 10 章第 7 節「更複雜的區域」（書頁 424 中到 427）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e126_corners.py`（`AdvCalcE126ZH` / `AdvCalcE126EN`），共用 `panel.py`、`fields.py`、`space.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[126]` / `FORMULAS_ADVCALC[126]`）
- 配音：`manim_lessons/samples/audio_e126/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:09、英文 2:23
- YouTube（私人）：中文 https://youtu.be/Q6O2zqUcilw ・ 英文 https://youtu.be/wqJATdrIqW4

## 這一集在做什麼

正方形 → 幾乎規則的定義 → H_p 與 S → 重新編號 → 定理 7.1 → 證明情況四 → 容量零 → 三角形 → 凹角 → 切開 → 第 10 章整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| n = 2、3、4 的方塊 | 面 4、6、8，稜（或角）4、12、24 |
| X = (x², xy)，正方形 | 四邊 1 + 1/2 + 0 + 0 = ∫3x = 3/2 |
| g = (1−a)²(1−b)²，X = (1, 2) | 兩個方向 −1/3、−2/3，兩邊相符 |
| 離角 δ 以內 | 貢獻恰為 3δ |
| 四個角 45°–161.6° | L 把兩邊送到座標軸，精確 |
| 凹角四邊形 | 角 233.1°；X = (x+1, y)，兩個三角形各 6，共同邊 ±3，總和 12 |

**書上沒有的例子：** 正方形、方塊、三角形、四邊形、凹角拉不直的理由（凹角裡有整條直線通過頂點）。習題 7.1–7.5（書頁 427–428）沒有解。

**書上的印錯：** **424 頁「subspaces of ℝ^(n−1)」應為 ℝⁿ**；**426 頁情況 (iv) 的兩個積分式漏掉負號**，畫面上都有說明。同頁「v^l = 0 for k = l ≤ n」應為 k ≤ l ≤ n，畫面沒有提。
