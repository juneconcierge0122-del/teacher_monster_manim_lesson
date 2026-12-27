# advcalc E119 — 第 10 章：單位分割

Chapter 10: Partitions of Unity

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 10 章第 2 節「單位分割」（書頁 405 中到 407）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e119_partitions_of_unity.py`（`AdvCalcE119ZH` / `AdvCalcE119EN`），共用 `panel.py`、`fields.py`、`space.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[119]` / `FORMULAS_ADVCALC[119]`）
- 配音：`manim_lessons/samples/audio_e119/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:05、英文 2:16
- YouTube（私人）：中文 https://youtu.be/P9c1cVi1JOw ・ 英文 https://youtu.be/NoGa9OXFF7I

## 這一集在做什麼

把函數切開 → 定義 2.1 → 命題 2.1 → 定義 2.2、定理 2.1 → exp(−1/u) → 各階導數 → (2.2) → 引理 → 證明一：方塊 → 證明二：削 → 證明三：除以總和。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 以整數為中心的 g_j | 每點總和為 1（誤差 < 1e-12） |
| 四組反例 | 各自恰好違反一個條件 |
| [j−1, j+1] 碰到緊緻集的個數 | 2、4、13 |
| P_k 的遞迴 | 1、s²、s⁴−2s³、s⁶−6s⁵+6s⁴，次數 2k；與差商相符 |
| 圓環 1 < x²+y² < 4 | g > 0 恰好在環內 |
| 直線的覆蓋、V₁–V₅ | [−1.5, 1.5] 上每點都被蓋住；ḡ_r > 0 只在 V_r 內 |
| 最後的 g_j | 每列總和為 1（誤差 < 1e-9） |

**書上沒有的例子：** 用整數切開直線、四組反例、圓環、直線的覆蓋、所有數字。

**書上的印錯：** 沒有印錯。
