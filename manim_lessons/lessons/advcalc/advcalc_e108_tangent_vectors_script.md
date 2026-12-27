# advcalc E108 — 第 9 章：切向量

Chapter 9: Tangent Vectors

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 9 章第 4 節「切空間」前半（書頁 373 到 374 中）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e108_tangent_vectors.py`（`AdvCalcE108ZH` / `AdvCalcE108EN`），共用 `panel.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[108]` / `FORMULAS_ADVCALC[108]`）
- 配音：`manim_lessons/samples/audio_e108/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:37、英文 2:31
- YouTube（私人）：中文 https://youtu.be/a0bn4GEjplM ・ 英文 https://youtu.be/d59kl7gxqo0

## 這一集在做什麼

曲線 → D_φ → 線性與乘法規則 → 相切 → 切向量是一類曲線 → 座標卡上的速度 → 每個向量都出現 → (4.3) → 長度沒有意義 → 加法 → 切空間。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 球面上 p = (2/3, 2/3, 1/3)、e = (1/3, −2/3, 2/3) | 單位、互相垂直，D 在 x、y、z 上是 e 的三個分量 |
| 另一條曲線 χ | 差商與大圓相同，誤差 < 1e-6 |
| 第一張卡 `ξ_α = (0, −3/4)` | 偏導數乘速度 = 1/3、−2/3、2/3 |
| 換卡矩陣 J = (0,−2; −2,0) | 四個向量用矩陣與直接算都相同 |
| 長度倍率 | `1/‖y‖²` |
| 點相加 | 兩張卡給出不同的點 (3/5,1/5) 與 (2,1) |

**書上沒有的例子：** 整個數值例子、χ、點相加的反例。

**書上的印錯：** 374 頁 `ξ_β` 那一式少一對括號：應為 `((β∘α⁻¹)∘(α∘φ))′(0)`。畫面沒有提。
