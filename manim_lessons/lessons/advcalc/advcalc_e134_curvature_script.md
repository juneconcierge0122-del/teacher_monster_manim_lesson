# advcalc E134 — 第 11 章：曲面怎麼彎

Chapter 11: How Surfaces Bend

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 11 章附錄 II「𝔼³ 中曲面的微分幾何」第一部分（書頁 459 中到 464 中）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e134_curvature.py`（`AdvCalcE134ZH` / `AdvCalcE134EN`），共用 `panel.py`、`fields.py`、`space.py`、`forms.py`、`surf.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[134]` / `FORMULAS_ADVCALC[134]`）
- 配音：`manim_lessons/samples/audio_e134/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:05、英文 2:10
- YouTube（私人）：中文 https://youtu.be/aG-OfYo1uMs ・ 英文 https://youtu.be/2NDdnwaJHsg

## 這一集在做什麼

值為向量的形式 → 法向量 → K → 標架 → (II.1)、(II.2) → (II.3)、(II.4) → (II.7)、(II.9) → (II.10) → 第二基本形式 → 紙捲成圓柱 → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 半徑 2 的球與圓柱，五個形式 | 與數值微分相符（surf.py） |
| 結構方程，球面三個點 | 兩邊相符 |
| z = xy，h = 0.5、0.1 | 法向量面積比趨近 −1；K = −(1+x²+y²)⁻² |
| 四個二次曲面在原點 | K = ac − b² = 1、0、−1、2 |
| 三個曲面、四個方向 | II = −(二階導數, n) |

**書上沒有的例子：** 所有曲面與數字。習題 II.1、II.2 沒有解，只用例子呈現結論。

**書上的印錯：** **461 頁 𝓕 的定義少了「單位正交」**，畫面上有說明。462 頁 (e_i, e_j) = δ_ik 應為 δ_ij，畫面沒有提。
