# advcalc E137 — 第 12 章：立體角

Chapter 12: Solid Angle

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 12 章第 1 節「立體角」（書頁 474 到 476 上）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e137_solid_angle.py`（`AdvCalcE137ZH` / `AdvCalcE137EN`），共用 `panel.py`、`fields.py`、`space.py`、`forms.py`、`potential.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[137]` / `FORMULAS_ADVCALC[137]`）
- 配音：`manim_lessons/samples/audio_e137/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:00、英文 2:09
- YouTube（私人）：中文 https://youtu.be/H2BQ5V8OjXU ・ 英文 https://youtu.be/HJtcbuKaSUE

## 這一集在做什麼

立體角 → 徑向形式 → 球體積 = 表面積 / n → τ → τ 的公式 → dτ = 0 → 同一個圓錐的三頂帽子 → 封閉曲面 → 折來折去 → 流量 → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| d(*r dr) | n 倍體積，精確 |
| τ = *r dr / rⁿ | 拉回與公式相同 |
| 立方體六個面 | 各佔六分之一 |
| 把球移開 | 包住原點 4π，沒有包住 0 |
| x / rᵏ 的散度 | 只有 k = n 是零 |

**書上沒有的例子：** 所有曲面與數字；平方反比流量的解釋。

**書上的印錯：** 沒有發現影響內容的印錯。
