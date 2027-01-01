# advcalc E135 — 第 11 章：曲面上的平行

Chapter 11: Parallel on a Surface

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 11 章附錄 II「𝔼³ 中曲面的微分幾何」第二部分（書頁 464 中到 470 中）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e135_parallel.py`（`AdvCalcE135ZH` / `AdvCalcE135EN`），共用 `panel.py`、`fields.py`、`space.py`、`forms.py`、`surf.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[135]` / `FORMULAS_ADVCALC[135]`）
- 配音：`manim_lessons/samples/audio_e135/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:11、英文 2:05
- YouTube（私人）：中文 https://youtu.be/iQnyyDZGz00 ・ 英文 https://youtu.be/BNM-beLf4kk

## 這一集在做什麼

平行的意思 → ω₁₂ → 等距曲面 → Gauss 曲率只看度量 → 不需要外面的空間 → 平行移動 → 緯線繞一圈 → 圓錐 → 測地曲率 → 測地線 → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 沿緯線平行移動一圈 | 轉角等於圍住的面積 |
| 兩個向量一起移動 | 夾角不變 |
| 圓錐繞尖點 | 攤平後方向改變，曲率集中在尖點 |
| 圓柱上的螺旋線 | 空間曲率不是零，測地曲率是零 |
| 球面測地線，逐步積分 | 走出大圓 |

**書上沒有的例子：** 所有曲面、曲線與數字。習題 II.3–II.10 沒有解，只用例子呈現。

**書上的印錯：** **465 頁 ω₁∧ω₂₁ 應為 ω₂∧ω₂₁**；**465 頁 dω₁₂ = ω₁₃∧ω₂₃ 應為 ω₁₃∧ω₃₂**；**466 頁「(II.4)」應為 (II.3)**；**467 頁的正負號前後不一致**，畫面上都有說明。畫面沒有提的：465 頁 −KΩ 要先拉回；468 頁 ω₁₂ = −dτ 應為 dτ；469 頁 (II.6) 的度量應為 p²du² + q²dv²，ω₁₂ 第二項正負號也不對。
