# advcalc E104 — 第 8 章：Sobolev 範數

Chapter 8: Sobolev Norms

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 8 章第 14 節後半（書頁 360 中到 362）。習題 14.18–14.30 只陳述並拿例子驗，不寫證明。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e104_sobolev_norms.py`（`AdvCalcE104ZH` / `AdvCalcE104EN`），共用 `panel.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[104]` / `FORMULAS_ADVCALC[104]`）
- 配音：`manim_lessons/samples/audio_e104/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:26、英文 2:30
- YouTube（私人）：中文 https://youtu.be/4Rxu6x4nZVU ・ 英文 https://youtu.be/bpk6ofznwZ8

## 這一集在做什麼

範數 `‖f‖_s` → s 是整數時是導數 → 負的 s → 算子 K 與等距 → 完備化 H_s → 對偶 →
Sobolev 不等式（`2s > n`）與臨界的反例 → (14.4) 與固定區域 Ω → 緊緻嵌入。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| `‖n‖_R²/√π`，R = 1、2、3 | 1.5、2.75、6.625；照書上印的係數 R = 3 是 3.3125 |
| `n cos kx` | s = −1 像 1/k，s = 0 不變，s = 1 像 k |
| `‖Kn‖_t = ‖n‖_{t+2}` | x 那邊積導數、ξ 那邊積權重，t = 0、1、2 都相同 |
| `e^{−|x|}` | s = 1 走向 2，s = 2 發散 |
| 對偶 | u = K⁻¹v 時等號成立 0.23259 |
| n = 1、s = 1 的最佳常數 | 1/√2，`e^{−|x|}` 達到 |
| s = 1/2 | `f_R(0) = ‖f_R‖² = asinh(R)/π`，比值沒有上界 |
| Ω = (0,1) 的正弦 | `1/√(1 + k²π²)` → 0；整條直線上平移的鐘形距離停在 1.15470 |

**一處印錯，畫面上有說明：** 14.18 係數的分子印成 R，應為 R!（R ≤ 2 看不出差別）。

**其他印錯，只記在這裡：** 360 頁 `(f,g)_s` 少了 `(2π)^{-n}` 與 ĝ 的共軛；「(15.3)」應為 (14.3)；14.19 的 `∂x₁²` 應為 `∂x_i²`；
14.24 提示最後的範數應為 `‖v‖_{−s}`；14.25 的 `dξ` 印在根號外。
