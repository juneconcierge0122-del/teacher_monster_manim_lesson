# advcalc E116 — 第 9 章：Riemann 度量

Chapter 9: Riemann Metrics

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 9 章第 9 節「Riemann 度量」前半（書頁 397 下到 400，到 (9.10)）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e116_riemann_metrics.py`（`AdvCalcE116ZH` / `AdvCalcE116EN`），共用 `panel.py`、`fields.py`、`space.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[116]` / `FORMULAS_ADVCALC[116]`）
- 配音：`manim_lessons/samples/audio_e116/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:29、英文 2:29
- YouTube（私人）：中文 https://youtu.be/-NxUO35WtxI ・ 英文 https://youtu.be/nGHExlh-VWs

## 這一集在做什麼

定義 → (9.1) → (9.2)、(9.3) → (9.5) → 什麼樣的 g 可以用 → 拉回 (9.6) 與退化 → 浸入 → (9.7) → (9.8) → (9.9) → (9.10)。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 度量 dx² + (1 + x²)dy² | 三點的長度 1、5/4、5/3 |
| (u, v) 卡上的 g | (1+4u², 2u; 2u, 1)，行列式恆為 1 |
| u = 1 的四個內積 | 公式與直接計算相同（5、2、0、1） |
| (9.5) 逐項展開 | 係數加總為 1、0、1 |
| 四個矩陣 | 兩個正定；(1,1;1,1) 得 0、(1,2;2,1) 得 −2 |
| 尖點 (t², t³) | 長度平方 4t² + 9t⁴，t = 0 時為 0 |
| 曲面 (s, t, st) | g = (1+t², st; st, 1+s²) |
| (9.7)、(9.9) | 有理角度下精確相符，三個方向兩兩垂直 |
| (9.8) | 四點與角度的差商相符 |

**書上沒有的例子：** 會變扁的單位圓、尖點、四個矩陣、曲面、所有數字。

**書上的印錯：** **399 頁推導最後一行，第一個偏導數的 `∂x^j` 應為 `∂x^i`**，畫面上有說明。
