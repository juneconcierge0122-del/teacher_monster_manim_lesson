# advcalc E117 — 第 9 章：長度與最短的曲線

Chapter 9: Length and Shortest Curves

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 9 章第 9 節「Riemann 度量」後半（書頁 400 下到 402）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e117_shortest_curves.py`（`AdvCalcE117ZH` / `AdvCalcE117EN`），共用 `panel.py`、`fields.py`、`space.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[117]` / `FORMULAS_ADVCALC[117]`）
- 配音：`manim_lessons/samples/audio_e117/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:27、英文 2:24
- YouTube（私人）：中文 https://youtu.be/zWDLdN5Nfqo ・ 英文 https://youtu.be/gPeFDPmNdi8

## 這一集在做什麼

C′ 的定義 → 速率 → 長度 (9.11) → 換參數 → (9.12) → 分段可微 → 平面的不等式 → 等號 → 球面 → 第一次到達 θ₁ → 大圓。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 拋物線在兩張卡 | ‖C′‖² 都是 1 + 4t² |
| C = (t − t³/3, t²) | 速率 1 + t²，長度 4/3；折線加倍，誤差除以 4 |
| 四種 φ | 前三種 4/3，來回那種 8/3 |
| 折線 | 2 + 1 + 5 = 8 |
| (t, kt(1−t))，k = 0、1、2、4 | ∫‖C′‖ ≥ ∫|r′| ≥ 1 |
| 球面上搖擺的路 | a = 0 時為 π/2，a 越大越長 |
| θ/θ₁ = 4t − 3t² | 第一次到 1 是 t = 1/3，總變化 5/3 |
| 緯線與大圓，Δφ = π/2 | 大圓較短，赤道上相等 |

**書上沒有的例子：** 上表的所有例子；「從最後一次離開原點算起」與「停在第一次是為了避開南極」兩個說明。402 頁的習題沒有解。

**書上的印錯：** 沒有印錯。402 頁「最短的曲線是大圓」要讀成比較短的那段弧，兩點正好相對時不唯一，畫面上有說明。
