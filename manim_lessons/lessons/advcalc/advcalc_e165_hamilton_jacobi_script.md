# advcalc E165 — 第 13 章：Hamilton–Jacobi 方程式

Chapter 13: The Hamilton–Jacobi Equation

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 13 章第 15 節「正則變換」後半（書頁 562 到 567），全書最後一集。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e165_hamilton_jacobi.py`（`AdvCalcE165ZH` / `AdvCalcE165EN`），共用 `panel.py`、`space.py`、`mech.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[165]` / `FORMULAS_ADVCALC[165]`）
- 配音：`manim_lessons/samples/audio_e165/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 2:59、英文 2:10
- YouTube（私人）：中文 https://youtu.be/aO6B2tP_KyI ・ 英文 https://youtu.be/fcg7KpGgjyk

## 這一集在做什麼

生成函數 → (15.9) → 新座標不動 → 振盪器（兩拍）→ 中心力（兩拍）→ 兩個中心（三拍）→ 全書結束。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 生成的變換 | Jacobi 行列式 1 |
| 落體代入 (15.9) | 零 |
| 中心力的時間與角度 | 與數值運動相同 |
| 兩個中心的 H，兩種座標 | 相同 |
| γ | 沿著軌道不變 |

**書上沒有的例子：** 所有數字；沿著軌道檢查 γ。

**書上的印錯：** **564 頁積分下限 0** 應為最近點；**565 頁從 0 積分應為 arcsin**；**566–567 頁 β 應為 B − A**；**567 頁 η² − 1 應為 1 − η²**，αξ + βη 前少 2m，畫面都有說明。
