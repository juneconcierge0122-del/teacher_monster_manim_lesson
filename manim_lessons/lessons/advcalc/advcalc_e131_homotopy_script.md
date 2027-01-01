# advcalc E131 — 第 11 章：同倫與閉形式

Chapter 11: Homotopy and Closed Forms

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 11 章第 5 節「Stokes 定理的應用」（書頁 449 到 451）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e131_homotopy.py`（`AdvCalcE131ZH` / `AdvCalcE131EN`），共用 `panel.py`、`fields.py`、`space.py`、`forms.py`、`surf.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[131]` / `FORMULAS_ADVCALC[131]`）
- 配音：`manim_lessons/samples/audio_e131/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:03、英文 2:11
- YouTube（私人）：中文 https://youtu.be/99qiDf8vz8o ・ 英文 https://youtu.be/FHyAtJQL9C8

## 這一集在做什麼

定理 5.1 → 同倫 → 命題 5.1 → 單連通 → 角度形式 → 命題 5.2 → d f = ω → ℝⁿ 上閉就是恰當 → 更高次 → 上同調 → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 曲面 (u, v, uv) 上三個形式 | 裡面與邊界相同 |
| t² 到 2t − t² 的同倫 | 端點不動；閉形式 1 = 1，y dx 得 1/3 與 2/3 |
| 角度形式 | 上半 π、下半 −π、繞原點 2π、不繞原點 0 |
| f = x²y + y，四個點、兩種走法 | 積分都等於 f |
| 差商在 (1, 1) | 2 + h 與 2 |
| 三個閉的二次形式 | ω = E⌟Ω/(m+2)，d ω = Ω 精確 |

**書上沒有的例子：** 所有曲面、曲線、形式；二次形式的位勢公式（限係數為 m 次齊次多項式）；上同調維數表是標準結果，沒有證明。

**書上的印錯：** **450 頁 (5.2) 的 C₁、C₂ 應為 C₀、C₁**；**450 頁直線同倫的 s 與 1 − s 寫反**；**451 頁 h¹ 應為 h**，畫面上都有說明。同頁係數 aⁱ 應為 aᵢ，畫面沒有提。
