# advcalc E118 — 第 10 章：緊緻性

Chapter 10: Compactness

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 10 章開頭與第 1 節「緊緻性」（書頁 403 到 405 中）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e118_compactness.py`（`AdvCalcE118ZH` / `AdvCalcE118EN`），共用 `panel.py`、`fields.py`、`space.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[118]` / `FORMULAS_ADVCALC[118]`）
- 配音：`manim_lessons/samples/audio_e118/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:29、英文 2:33
- YouTube（私人）：中文 https://youtu.be/dS0FrvAJAEs ・ 英文 https://youtu.be/q4YXey4ZFv4

## 這一集在做什麼

兩個條件 → (i) 開覆蓋 → (ii) 閉集 → ℝⁿ 的判準 → (iii) 有限聯集 → (iv) 連續像 → 球面 → 開集的窮盡 → 命題 1.1 → 命題 1.2 → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| (1/n, 2) 蓋 (0, 1] | 前 n 個漏掉 1/n；加上 (−1/10, 1/10)，再要第 11 個就蓋住 [0, 1] |
| 以整數為中心的區間 | 三段各需 2、2、3 個（貪婪法，最少） |
| 從南極投影 | z ≥ 0 時 ‖φ₁‖ ≤ 1；(4/5, −3/5) 得 2 |
| 斜線編號 | i = (j+n−2)(j+n−1)/2 + j，15 項逐項核對 |
| 半徑 1 的圓盤蓋 [−r, r]² | 4r² 個，格子的角到圓心 √½ < 1 |

**書上沒有的例子：** 所有測試集合、映射、區間、圓盤。

**書上的印錯：** **404 頁「the map φ₁ of Section 8.1」應為 9.1**，畫面上有說明。
