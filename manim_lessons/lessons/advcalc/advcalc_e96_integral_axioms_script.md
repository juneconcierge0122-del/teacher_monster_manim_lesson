# advcalc E96 — 第 8 章：積分的公理

Chapter 8: Axioms for Integration

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 8 章第 9 節「積分的公理」（書頁 336 到 338）。整節沒有習題。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e96_integral_axioms.py`（`AdvCalcE96ZH` / `AdvCalcE96EN`），共用 `panel.py` 與 `paving.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[96]` / `FORMULAS_ADVCALC[96]`）
- 配音：`manim_lessons/samples/audio_e96/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:44、英文 2:47
- YouTube（私人）：中文 https://youtu.be/DHObQ9DgeRQ ／ 英文 https://youtu.be/VrVjzmtQN18

## 這一集在做什麼

容量存在而且唯一，但還不會算，所以改問一個更大的問題：不只量集合，也量函數。
先備好支集（取閉包）與特徵函數（交集變相乘、聯集變相加扣重複），再寫 ℱ1–ℱ3 與 ∫1–∫4。
**命題 9.1**：`ν(A) = ∫ e_A` 滿足 μ1–μ4，由唯一性在鋪砌集上就是 μ；有容量的集合再用內外鋪砌夾住。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| (9.1)、(9.2) 可以是真包含 | `f + g` 在前半抵銷，支集剩 [1/2, 1]；兩個帳篷只碰一點，乘積支集是空集合 |
| (9.6)、(9.7) | 四個點涵蓋四種情況；面積 5/4 + 5/4 − 1/4 = 9/4，與逐格計算一致 |
| 只用公理得出的值 | 半個區間的積分是 1/2 |
| 三角形的內外鋪砌 | 逐格數出來等於 `(N−1)/2N` 與 `(N+1)/2N` |
| ∫5 的例子 | 3/8 ≤ 1 × 3/2 |

**∫5 的 `μ(supp f)` 讀成外容量。** 緊緻的支集不一定有容量，書上證明取下確界得到的也是外容量，所以畫面寫 `μ̄`。
