# advcalc E123 — 第 10 章：密度的 Lie 導數

Chapter 10: The Lie Derivative of a Density

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 10 章第 5 節「密度的拉回與 Lie 導數」（書頁 416 中到 419 中）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e123_lie_derivative_of_densities.py`（`AdvCalcE123ZH` / `AdvCalcE123EN`），共用 `panel.py`、`fields.py`、`space.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[123]` / `FORMULAS_ADVCALC[123]`）
- 配音：`manim_lessons/samples/audio_e123/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:11、英文 2:21
- YouTube（私人）：中文 https://youtu.be/fbfjJ8ei_v0 ・ 英文 https://youtu.be/uFLR-tcNUdE

## 這一集在做什麼

(5.1) → 是密度 → (5.2) → (5.3)、命題 5.1 → 流動 → 行列式的導數 → 命題 5.2 → 散度 → 換卡 → 移動的區域 → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| φ = (x², xy)，J 的行列式 | 2x²，四點精確相符 |
| φ*ρ(Aξ)，五個 A | 都是 \|det A\| 的 2 倍 |
| [1,2]×[0,1] 與它的像，三個密度 | 兩邊都是 14/3、62/5、15/4 |
| (det(I+tB) − 1)/t | 精確等於 tr B + t det B |
| 流動 (eᵗx, e^(t/2)y)，ρ = 1+y² | 對 t 微分 = 3/2 + 5y²/2 |
| x∂x + y∂y，三張卡 | 都是 2ρ |
| 移動的長方形 | 變化率趨近 7/3 |

**書上沒有的例子：** 映射、流動、所有密度、座標卡和數字。極座標只算了一個特定的向量場，沒有推導習題 7.3 的一般公式。

**書上的印錯：** **416 頁 (5.2) 最後的 ρ 少了下標 β**，畫面上有說明。同頁「pullback of ρ by φ*」應為「by φ」，畫面沒有提。
