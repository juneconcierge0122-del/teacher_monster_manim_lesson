# advcalc E122 — 第 10 章：曲面的面積

Chapter 10: The Area of a Surface

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 10 章第 4 節「Riemann 度量的體積密度」後半（書頁 412 下到 414）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e122_area_of_surfaces.py`（`AdvCalcE122ZH` / `AdvCalcE122EN`），共用 `panel.py`、`fields.py`、`space.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[122]` / `FORMULAS_ADVCALC[122]`）
- 配音：`manim_lessons/samples/audio_e122/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:05、英文 2:21
- YouTube（私人）：中文 https://youtu.be/LZ23XSHHvhI ・ 英文 https://youtu.be/8_RGN_51tDY

## 這一集在做什麼

兩個浸入 → 密度的差 → 為什麼要上界 → 切平面的平板 → 趨近 → 面積 → 階梯 → 燈籠 → (4.2) → (4.3)、(4.4) → 四種東西。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| (s, t, st) 的 σ | √(1+s²+t²)；行列式與外積相符 |
| 壓扁的曲面 | 差 ≤ √2 × 偏導數差的總和 |
| 沒有上界 | 同樣動 0.1，差 0.1、1、10 |
| 平板與三角形，n = 1、3、9、27 | 都趨近 5.1232；平板誤差每次約剩 1/9 |
| 階梯 | 距離趨近 0，長度恆為 2 |
| 燈籠 | m = n 趨近 2π；m = n² 趨近 31.6365；m = n³ 發散 |
| ρ(ξ₁, ξ₂) | 換一張卡計算，四列都相同 |

**書上沒有的例子：** 馬鞍面、階梯、燈籠（有名的例子，書上沒有）、所有矩陣。K = L 是曲面在空間裡的情形，自己補的說明。習題 4.1–4.7 沒有解。

**書上的印錯：** **412 頁「induced by φ_i」應為 φ₁**，畫面上有說明。
