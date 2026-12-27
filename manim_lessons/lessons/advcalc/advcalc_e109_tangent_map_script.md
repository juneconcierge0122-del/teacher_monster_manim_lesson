# advcalc E109 — 第 9 章：切映射

Chapter 9: The Tangent Map

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 9 章第 4 節「切空間」後半（書頁 374 下到 376 中）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e109_tangent_map.py`（`AdvCalcE109ZH` / `AdvCalcE109EN`），共用 `panel.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[109]` / `FORMULAS_ADVCALC[109]`）
- 配音：`manim_lessons/samples/audio_e109/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:29、英文 2:31
- YouTube（私人）：中文 https://youtu.be/9L16fJGXrCY ・ 英文 https://youtu.be/mRwvy3-yQVE

## 這一集在做什麼

映射送曲線 → 與代表無關 → 矩陣 → 線性 → 連鎖律 (4.4) → 平坦空間 → 切平面 → 箭頭只是圖 → (4.5) → (4.6) → dψ 與極座標。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| ψ = (u²−v², 2uv)，p = (1, 1/2) | J = (2,−1; 1,2)，沿直線與拋物線的差商都走向 (2,1) |
| 線性近似的誤差 | `2ε²`，除以 ε 走向零 |
| 連鎖律 | 平方兩次 = w⁴，`4w³ = 1 + (11/2)i` |
| 第二個矩陣取錯點 | 三個向量全都不對 |
| 球面切平面 | 四個方向與半徑內積 = 0 |
| (4.5)、(4.6) | 四個函數兩邊相同，X Y 那列是 11/4 |
| 極座標 | det 從 4r² 變成 4r |

**書上沒有的例子：** 平方映射、橢圓、極座標對照。

**書上的印錯：** 375 頁「hyperplane through x」應為通過 ψ(x)；376 頁 `T_{*x}(M)` 應為 `T_x(M)`。畫面沒有提。
