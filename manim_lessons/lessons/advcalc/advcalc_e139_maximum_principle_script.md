# advcalc E139 — 第 12 章：極大值原理

Chapter 12: The Maximum Principle

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 12 章第 3 節「極大值原理」（書頁 477 到 479）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e139_maximum_principle.py`（`AdvCalcE139ZH` / `AdvCalcE139EN`），共用 `panel.py`、`fields.py`、`space.py`、`forms.py`、`potential.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[139]` / `FORMULAS_ADVCALC[139]`）
- 配音：`manim_lessons/samples/audio_e139/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:09、英文 2:03
- YouTube（私人）：中文 https://youtu.be/bZFs_rBrC-c ・ 英文 https://youtu.be/tWBdR-HPbCI

## 這一集在做什麼

沒有山頂 → 平均等於最大值 → 一串球 → 命題 3.1 → 命題 3.2 → 最小值 → 命題 3.3 → 小改變 → 無界區域 → Dirichlet 問題 → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 三個調和函數，半徑 1/4、1/2、1 | 最大值都在邊上 |
| 有凹下的函數 | 平均小於最大值 |
| 正方形上四個函數，格點搜尋 | 八個極值全在邊上 |
| 邊界加上 ε sin k(x+2y) | 裡面的差不超過 ε |
| 格點反覆平均 | 中心趨近 1/4 |

**書上沒有的例子：** 所有函數與格點計算；eˣ sin y 在帶狀區域的反例。

**書上的印錯：** 沒有發現影響內容的印錯。
