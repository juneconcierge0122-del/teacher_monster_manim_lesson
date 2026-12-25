# advcalc E102 — 第 8 章：絕對可積的函數

Chapter 8: Absolutely Integrable Functions

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 8 章第 13 節「絕對可積的函數」（書頁 351 到 355 上半）。355 的習題 13.1–13.3（含高斯積分）只提到，不解。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e102_absolutely_integrable.py`（`AdvCalcE102ZH` / `AdvCalcE102EN`），共用 `panel.py` 與 `paving.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[102]` / `FORMULAS_ADVCALC[102]`）
- 配音：`manim_lessons/samples/audio_e102/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:24、英文 2:38
- YouTube（私人）：中文 https://youtu.be/eBrtbTfgXXQ ・ 英文 https://youtu.be/-i0txe3wN-g

## 這一集在做什麼

截斷 `f_A^M` → 定義（任給 ε 有 `A_ε`，外面怎麼取怎麼切都小於 ε）→ 兩個次方判準（無窮遠 `k > n`、一點附近 `k < n`）→
均勻絕對可積與積分的極限 → 命題 13.1（換順序）、13.3（積分號下微分）→ 變數變換公式。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| `x^(−1/2)` 接 `x^(−2)` | 截斷後 `3 − 2/M`；對照組 `1/x` 是 `1 + 2 log M` |
| 平面上的次方 k = 1、2、3 | 環 `1 ≤ r ≤ R` 只有 k = 3 停在 2π；挖洞 `δ ≤ r ≤ 1` 只有 k = 1 停 |
| `cos(x/k)/(1 + x²)` | `πe^(−1/k)`，與 g 的差不超過 `1/2k²` |
| `exp(−xy)`，`1 ≤ x ≤ 2` | 兩個順序分開數值積，都走向 log 2 |
| `(x² − y²)/(x² + y²)²` | ±π/4；切片的絕對值積分 `1/x − 1/(1 + x²)` 沒有上界 |
| `exp(−t|x|)`，t = 3/2 | 差商 → −8/9 |
| `1/(1 + r²)²` 在整個平面 | 圓盤與正方形兩種窮舉都走向 π |

除了 `f_k = k⁻ⁿ e_□` 之外，例子都是自己加的。

**352 頁有四處印錯，不影響結論，畫面沒有提：** `Cl_n` 應為 `CΩ_n`；`‖x − x₀‖^k` 少了負號；
`C^(n−1)` 應為 `Cⁿ`；最後一個指數 `(k − n)/n` 應為 `(k − n)/k`。
另外截斷的定義在 `f < −M` 時也取 `+M`；因為 A_ε 上 f 有界，不影響極限。
