# advcalc E164 — 第 13 章：正則變換

Chapter 13: Canonical Transformations

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 13 章第 15 節「正則變換」前半（書頁 558 到 562）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e164_canonical_transformations.py`（`AdvCalcE164ZH` / `AdvCalcE164EN`），共用 `panel.py`、`space.py`、`mech.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[164]` / `FORMULAS_ADVCALC[164]`）
- 配音：`manim_lessons/samples/audio_e164/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 2:54、英文 2:05
- YouTube（私人）：中文 https://youtu.be/g0eckND9JuY ・ 英文 https://youtu.be/Vtxndw09nnQ

## 這一集在做什麼

只留下 Ω → 偶數維 → 作用角座標 → 等速 → (15.2) → 定義 → (15.5) → (15.6) → (15.7) → 攝動 → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 奇數維反對稱矩陣 | 行列式為零 |
| I、φ 座標 | Jacobi 行列式 1 |
| dH/dt | 等於 ∂H/∂t |
| 兩個變換接起來 | 與修正後的 (15.5) 相同 |
| 單擺的流 | 面積不變 |

**書上沒有的例子：** 所有例子與數字；攝動例子 q⁴/200。

**書上的印錯：** **(15.5) 兩個變換寫反**，應為 W(ψ∘φ) = φ*W(ψ) + W(φ)；**(15.4) 的拉回應為 φ 的反函數**，畫面有說明。
