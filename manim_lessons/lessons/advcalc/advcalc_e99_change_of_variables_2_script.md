# advcalc E99 — 第 8 章：變數變換（下）

Chapter 8: Change of Variables, Part Two

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 8 章第 11 節「變數變換公式」後半（書頁 344 到 345 上半）。345 的習題 11.1–11.5 不解。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e99_change_of_variables_2.py`（`AdvCalcE99ZH` / `AdvCalcE99EN`），共用 `panel.py` 與 `paving.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[99]` / `FORMULAS_ADVCALC[99]`）
- 配音：`manim_lessons/samples/audio_e99/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:35、英文 2:37
- YouTube（私人）：中文 https://youtu.be/rZgYMfnmq0M ・ 英文 https://youtu.be/fgu4H_FgCdU

## 這一集在做什麼

從引理 11.1（只對集合、只有一邊）走到定理：合成仍有容量 → 引理 11.2（非負函數，`≤`）→
同一條用在 `φ⁻¹` 上，行列式相乘等於一 → 引理 11.3（`=`）→ 有正有負的函數靠線性。
最後是極座標 (11.6)：條件在圓心與正 x 軸上不成立，用細帶 `D_ε` 挖掉再取極限。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 壞集合搬回去 | `μ(φ⁻¹A) = 2s`、`μ(A) = 7s/4`，在 `Kμ(A)`（K = 2）之內 |
| `f = u` 的下和 | 0.25000 → 0.51749（r = 6），極限 53/96 |
| 一塊 `[3/4,1) × [1/2,3/4)` | 3/64 < 7/128；來處的面積 0.0761，與 1/16 不同 |
| 反映射的導數 | 用差分另外算，行列式與 `det J` 相乘為 1 |
| 四個函數 1、u、v、uv | 只用邊界（Green）與在正方形上積多項式，**有理數恆等** |
| `u − v` | 181/192 − 7/8 = 13/192 |
| 極座標的格子 | 面積恰為 `r̄ Δr Δθ` |
| 圓盤上 `x² + y²` | 1.51689 < π/2 < 1.62014（r = 7） |

**兩處沒有照書上的字面：**
- 墊高用的 `M e_□`，方塊包住支集但可能超出 V，那樣 `f + M e_□` 就不滿足 `supp ⊂ V`；改用 `supp f ⊂ A ⊂ V` 的有容量集合 A。
- U 的定義印成 `0 < θ ≤ 2π`，不是開集；應為 `< 2π`。
