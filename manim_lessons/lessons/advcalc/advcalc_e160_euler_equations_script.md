# advcalc E160 — 第 13 章：Euler 方程式

Chapter 13: Euler's Equations

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 13 章第 11 節「Euler 方程式」（書頁 541 到 544）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e160_euler_equations.py`（`AdvCalcE160ZH` / `AdvCalcE160EN`），共用 `panel.py`、`space.py`、`mech.py`、`rigid.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[160]` / `FORMULAS_ADVCALC[160]`）
- 配音：`manim_lessons/samples/audio_e160/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 2:53、英文 2:04
- YouTube（私人）：中文 https://youtu.be/iAjKi6gUHMo ・ 英文 https://youtu.be/in9kVKv_sJ8

## 這一集在做什麼

同一個 V → 哪些流形 → 半平面 → (11.1) → (11.1′) → 度量 → (11.2) → (11.5) → 檢查正負號 → 先速度後位置 → 剛體。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 𝒜 在四個點 | 相同 |
| 𝒜 與 Lie 括號 | 差一個負號 |
| 真正運動的 dv/dt | 與修正後的公式相同 |
| 測地線 | 半圓，a² + b² = 1 |

**書上沒有的例子：** 上半平面的例子、球面的說明與所有數字。

**書上的印錯：** **(11.2)、(11.5) 的 𝒜 項正負號相反**，最後一項應為 ⟨·, dU⟩，畫面有說明；§12 的 (12.3)、(12.4) 又用回正確的符號。
