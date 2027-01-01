# advcalc E127 — 第 11 章：外微分形式

Chapter 11: Exterior Differential Forms

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 11 章開頭與第 1 節「外微分形式」（書頁 429 到 433 上）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e127_exterior_forms.py`（`AdvCalcE127ZH` / `AdvCalcE127EN`），共用 `panel.py`、`fields.py`、`space.py`、`forms.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[127]` / `FORMULAS_ADVCALC[127]`）
- 配音：`manim_lessons/samples/audio_e127/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:07、英文 2:20
- YouTube（私人）：中文 https://youtu.be/Te8G8mi_QtY ・ 英文 https://youtu.be/GIEbfF4TgaU

## 這一集在做什麼

曲線積分 → 定義 → (1.1) → 外積 → (1.4) → (1.5)、(1.6) → 沿流動微分 → (1.7) → (1.9)、(1.10) → (1.13) → 與密度比較。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| ω = y dx + 2x dy，同一條曲線四種走法 | 5/3、5/3、5/3、−5/3 |
| x dx∧dy 在 (2, 1)，五對向量 | 2、−2、10、−10、0 |
| dx∧dy 在極座標 | 都是 r |
| 四組外積 | 符合 (−1)^(pk) |
| φ = (x, xy) | φ*ω = x dx∧dy，x < 0 時為負 |
| 流動 (eᵗx, e²ᵗy) | 倍數 e³ᵗ，變化率趨近 3 |
| y¹ = u+v²，y² = uv | (u − 2v²) du∧dv |
| 曲面 (u, v, uv)，四個二次形式 | 精確 |

**書上沒有的例子：** 曲線、映射、流動、曲面與所有形式，都由 `forms.py` 以分數精確計算。次數書上寫 q，這裡寫 k。

**書上的印錯：** **430 頁結合律把 ω₃ 印成 ω₂**；**431 頁說 D_X 的公式在第 3 節，實際在第 6 節**；**432 頁 (1.10) 矩陣最後一格分母的 y 應為 x**，畫面上都有說明。同頁「∧^q(W₂)」應為 W，畫面沒有提。
