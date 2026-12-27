# advcalc E120 — 第 10 章：密度

Chapter 10: Densities

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 10 章第 3 節「密度」（書頁 408 到 411 中）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e120_densities.py`（`AdvCalcE120ZH` / `AdvCalcE120EN`），共用 `panel.py`、`fields.py`、`space.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[120]` / `FORMULAS_ADVCALC[120]`）
- 配音：`manim_lessons/samples/audio_e120/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:13、英文 2:18
- YouTube（私人）：中文 https://youtu.be/DVnECN79qgI ・ 英文 https://youtu.be/wE-k1B0H9pk

## 這一集在做什麼

函數不能積分 → 定義 3.1、(3.1) → 一組圖冊就夠 → (3.2) 正負與支集 → (3.3)–(3.6) → 定理 3.1、(3.7) → (3.8) 唯一 → (3.9) 存在 → (3.10)、(3.11) → 球面 → 低維度。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 1 < x < 2，三張卡 x、x²、1/x | ∫1 = 1、3、1/2；∫x = 3/2、14/3、log 2 |
| 同一個密度 | 三張卡都是 1 與 3/2 |
| 行列式相乘 | 四點精確相符 |
| (x−1)(2−x) | 三張卡都是 1/6 |
| 圓，ρ = 1 + cos θ，δ = 0.5、1、1.4 | 兩塊大小不同，總和都是 2π |
| 同一塊，θ 與 tan(θ/2) | 積分相同（誤差 < 1e-7） |
| 球面，sin θ cos²θ | 分格加總趨近 4π/3 |

**書上沒有的例子：** 區間的三張卡、所有密度、圓的三種切法、支集的反例。

**書上的印錯：** **409 頁 (3.6) 印成等號，其實只有 supp(fρ) ⊂ supp f ∩ supp ρ**（反例：[0,1] 與 [1,2]），畫面上有說明。球面例子書上拿掉整個大圓，拿掉半圈就夠，也有說明。
