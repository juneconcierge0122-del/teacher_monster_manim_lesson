# advcalc E129 — 第 11 章：算子 d

Chapter 11: The Operator d

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 11 章第 3 節「算子 d」（書頁 438 中到 441）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e129_operator_d.py`（`AdvCalcE129ZH` / `AdvCalcE129EN`），共用 `panel.py`、`fields.py`、`space.py`、`forms.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[129]` / `FORMULAS_ADVCALC[129]`）
- 配音：`manim_lessons/samples/audio_e129/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:05、英文 2:19
- YouTube（私人）：中文 https://youtu.be/QmELtIQSdoM ・ 英文 https://youtu.be/D3C4Uy-CKB4

## 這一集在做什麼

要什麼樣的 d → (3.1) → 三角形 → 定理 3.1 → (3.3) → 混合偏導數 → 正負號 → (3.4) → (3.5) → (3.6) → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| z dx 與 z dy 的乘積法則 | 相減得 2z，相加得 0 |
| f = x² + y 繞三角形一圈 | 4、−1、−3，總和 0 |
| 三個函數的混合偏導數 | 兩種順序相同 |
| d b 越過 p 個因子 | (−1)^p |
| 三個一次形式 | dω ≠ 0，d(dω) = 0 |
| φ = (u², uv)，三個形式 | d(φ*ω) = φ*(dω)，精確 |
| X = (x, 2y)，四個形式 | D_X d = d D_X，精確 |

**書上沒有的例子：** 所有形式、映射與流動。習題 3.1–3.4（書頁 441–442）沒有解，也沒有用星算子。

**書上的印錯：** 這一節沒有發現影響內容的印錯。
