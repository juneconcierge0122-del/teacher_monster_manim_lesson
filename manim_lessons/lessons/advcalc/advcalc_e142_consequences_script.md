# advcalc E142 — 第 12 章：Poisson 公式的後果

Chapter 12: What the Poisson Formula Implies

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 12 章第 6 節「Poisson 積分公式的後果」（書頁 485 到 487）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e142_consequences.py`（`AdvCalcE142ZH` / `AdvCalcE142EN`），共用 `panel.py`、`fields.py`、`space.py`、`forms.py`、`potential.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[142]` / `FORMULAS_ADVCALC[142]`）
- 配音：`manim_lessons/samples/audio_e142/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:05、英文 1:58
- YouTube（私人）：中文 https://youtu.be/HMozMIWPMnI ・ 英文 https://youtu.be/pp1BFVnWj8A

## 這一集在做什麼

無限次可微 → 命題 6.1 → (6.2) → 收斂到多遠 → 照次數加 → 命題 6.3 → 一般光滑函數 → (6.3) → (6.4) → 命題 6.4 → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 只用邊界值算三階導數 | 與 eˣ cos y 的導數相同 |
| eˣ cos y 加到 8 次 | 1.46865，真值 1.46869 |
| log‖x − p‖ 的級數 | 球內收斂，(−1.1, 0) 發散 |
| (0.6, 0.6) 拆成單項式 | 絕對值的和發散 |
| Re zᵏ 與 sin kx 的導數 | 前者有界，後者到 k |

**書上沒有的例子：** 所有函數；exp(−1/x²) 與 sin(k²x)/k 的對照。

**書上的印錯：** **486 頁命題 6.2 的級數要先照次數加**；**487 頁「最小的常數」應為最大的**，畫面上都有說明。485 頁「由 (5.4)」應為 (6.1)，畫面沒有提。
