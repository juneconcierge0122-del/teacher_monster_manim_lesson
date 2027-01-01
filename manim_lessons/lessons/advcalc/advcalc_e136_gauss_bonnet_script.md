# advcalc E136 — 第 11 章：曲率的總和

Chapter 11: Total Curvature

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 11 章附錄 II「𝔼³ 中曲面的微分幾何」第三部分（書頁 470 下到 473）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e136_gauss_bonnet.py`（`AdvCalcE136ZH` / `AdvCalcE136EN`），共用 `panel.py`、`fields.py`、`space.py`、`forms.py`、`surf.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[136]` / `FORMULAS_ADVCALC[136]`）
- 配音：`manim_lessons/samples/audio_e136/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:07、英文 2:06
- YouTube（私人）：中文 https://youtu.be/mW9Ntl0Hlw0 ・ 英文 https://youtu.be/kvj--xDQzxU

## 這一集在做什麼

邊界積分與曲率 → 指數 → 挖掉零點 → 小圈的極限 → 主要公式 → 球面 → 橢球 → 甜甜圈 → 測地三角形 → 切成多邊形 → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 球面的環帶 | 邊界積分 = −∫KΩ |
| 四個平面向量場的零點 | 指數 1、1、−1、2 |
| 北極周圍的小圈 | 趨近 1 |
| 四個橢球 | ∫KΩ = 4π |
| 甜甜圈 | ∫KΩ = 0 |
| 測地三角形 | 內角和 − π = ∫KΩ |

**書上沒有的例子：** 所有曲面、向量場與三角形。習題 II.11–II.20 沒有解，只用例子呈現。

**書上的印錯：** **473 頁 f − e + v 的公式漏了 1/2π**，畫面上有說明。同頁習題 II.18 少了 −Σαᵢ，畫面沒有提。
