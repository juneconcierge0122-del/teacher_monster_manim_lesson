# advcalc E140 — 第 12 章：Green 函數

Chapter 12: Green's Functions

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 12 章第 4 節「Green 函數」（書頁 479 到 481）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e140_green_functions.py`（`AdvCalcE140ZH` / `AdvCalcE140EN`），共用 `panel.py`、`fields.py`、`space.py`、`forms.py`、`potential.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[140]` / `FORMULAS_ADVCALC[140]`）
- 配音：`manim_lessons/samples/audio_e140/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:06、英文 2:03
- YouTube（私人）：中文 https://youtu.be/Qui19dKiiLw ・ 英文 https://youtu.be/MrVscgCox00

## 這一集在做什麼

只用邊界值 → K → G = K + h → 上半平面 → 一維 → (4.3) → 對稱的理由 → (4.4) → Δ F = f → (4.6) → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| K 的總流量 | n = 2、3 都是 1 |
| G(x, y) = G(y, x) | 圓盤與球，相同 |
| (4.4)，四個函數 | 兩項分別積分，相加等於 u(x) |
| Δ F = 1 | 積分等於 (r²−1)/4 |
| 左右半圓的權重 | 總和 1 |

**書上沒有的例子：** 一維的 Green 函數、上半平面與圓盤的數字。

**書上的印錯：** **479 頁 n ≥ 3 的 K 少一個負號**，畫面上有說明；補上之後 *dK、K₂、(4.4)、(4.6) 才一致。**手上的 PDF 缺第 480 頁**，G 的定義與 (4.3) 證明的開頭是依前後文重建的，畫面上有說明。
