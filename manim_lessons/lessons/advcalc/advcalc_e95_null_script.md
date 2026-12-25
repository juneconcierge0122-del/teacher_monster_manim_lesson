# advcalc E95 — 第 8 章：容量零與線性變形

Chapter 8: Null Sets and Linear Maps

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 8 章第 7 節「什麼樣的集合有容量」與第 8 節「線性變形下的行為」（書頁 333 到 336）。335 與 336 各有一條隨文的 `Exercise.`，本集不解。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e95_null.py`（`AdvCalcE95ZH` / `AdvCalcE95EN`），共用 `panel.py` 與 `paving.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[95]` / `FORMULAS_ADVCALC[95]`）
- 配音：`manim_lessons/samples/audio_e95/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:39、英文 2:43
- YouTube（私人）：中文 https://youtu.be/npZZpyGnZ_E ／ 英文 https://youtu.be/BXnNbQHPopw

## 這一集在做什麼

**§7 供應容量零的集合。** 引理 7.1 把「用鋪砌蓋」換成「用有限多顆球蓋」，因為球碰上 Lipschitz 映射時，
像落在半徑放大 K 倍的球裡，所以總大小最多乘上 `K ⁿ`。命題 7.2、7.3 由此得到低維的可微像容量為零，
命題 7.4 再接回命題 6.1：邊界由有限多段這種像蓋住的集合都有容量。

**§8 是同一件事用在線性映射上。** `μ ′ ( A ) = μ ( L A )` 滿足前三條公理，所以只差一個常數；
旋轉的常數是一（單位球送回自己），常數隨合成相乘，`L = P O`、`P = O₁ D O₁⁻¹`，只剩 D 的對角元素相乘。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 外切與內接立方體的倍率 `( √n ) ⁿ` | 1、2、5.196、16（n = 1…4）；書上的 `2ⁿ(√n)ⁿ`、`3ⁿ(√n)ⁿ` 較鬆，並列 |
| 線段（長度平方 13/9）用 m 顆球蓋 | 0.28362 → 0.00443，m 變四倍總和剩四分之一 |
| Lipschitz 常數 | `sup ‖J‖ = 1.618 < K = 2`；J 是仿射、範數是凸函數，所以上確界在角點，**不是取樣** |
| Hilbert 曲線每層走過所有格子 | 總和恆為 1；拋物線 0.3750 → 0.0293 |
| 拋物線與直線之間的區域 | 0.16369 < 1/6 < 0.16948（r = 9） |
| 四步分解的面積 | 1、1、1、3/2、3/2，四個因子乘起來剛好是 L（有理數恆等） |
| L 的像用格子夾 | 1.4701 ≤ 3/2 ≤ 1.5300（r = 7） |

**Hilbert 曲線是自己加的例子**，用來說明命題 7.1 的條件不能只放寬成連續。
