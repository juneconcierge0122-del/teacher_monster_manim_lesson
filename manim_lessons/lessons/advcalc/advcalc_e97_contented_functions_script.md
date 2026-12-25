# advcalc E97 — 第 8 章：有容量函數的積分

Chapter 8: Integrating Contented Functions

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 8 章第 10 節「有容量函數的積分」（書頁 338 到 342 上半）。習題 10.1 隨文、10.2 與 10.3 在 342，本集不解。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e97_contented_functions.py`（`AdvCalcE97ZH` / `AdvCalcE97EN`），共用 `panel.py` 與 `paving.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[97]` / `FORMULAS_ADVCALC[97]`）
- 配音：`manim_lessons/samples/audio_e97/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:37、英文 2:44
- YouTube（私人）：中文 https://youtu.be/Gd7afNM3xY0 ／ 英文 https://youtu.be/GnHX94qhInU

## 這一集在做什麼

跟造容量同一套步驟：公理先逼出鋪砌函數，再用逼近放大。
定義 10.2 容許一小塊集合完全不管，其餘地方誤差小於 ε；相加、相乘、平移都封閉。
命題 10.3 換成上下兩個鋪砌函數夾住，定理 10.1 由此得到存在與唯一；命題 10.4 換成「除了一小塊，均勻連續」。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 兩種切法的和 | 三塊與五塊都是 7/2 |
| 主例 `x² + (1/2)[x ≥ 1/3]` | 跳躍點不在任何二進格線上，每層剛好一格要丟；積分 2/3 |
| 相加的誤差（r = 4，取樣） | 0.1182 < 2ε = 0.2422 |
| 相乘的誤差（r = 4，取樣） | 0.0226，上限 0.3779 |
| 上下夾 | 0.66585 < 2/3 < 0.66732（r = 10），差恰為 `3/2N` |
| (10.6) | 1/8 + 11/32 − 23/192 = 67/192 |
| 中點 Riemann 和 | 0.667316（r = 8） |

**兩處沒有照書上的字面：**
- 命題 10.2 的證明把要丟掉的集合印成 `|p|`；由上一行 `μ(B − |p|) < δ` 可知應為 `B − |p|`。
- 命題 10.3 的證明用 `m e_P` 修正。定義沒有限制 g 在壞集合上的值，而且就算截到 `|g| ≤ m`，兩者仍可差 2m
  （`f = −1`、`g = 1`、`m = 1` 時 `g − m = 0 > f`），所以本集先截 g 再用 `2m`。
