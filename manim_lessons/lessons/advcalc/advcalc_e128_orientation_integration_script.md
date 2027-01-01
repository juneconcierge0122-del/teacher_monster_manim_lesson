# advcalc E128 — 第 11 章：定向與積分

Chapter 11: Orientation and Integration

依據 Lynn H. Loomis & Shlomo Sternberg, *Advanced Calculus*, revised edition, Jones and Bartlett, 1990。本集對應第 11 章第 2 節「定向流形與外微分形式的積分」（書頁 433 中到 438 中）。

- 場景檔：`manim_lessons/lessons/advcalc/advcalc_e128_orientation_integration.py`（`AdvCalcE128ZH` / `AdvCalcE128EN`），共用 `panel.py`、`fields.py`、`space.py`、`forms.py`
- 腳本與公式：`manim_lessons/localization/advcalc.py`（`TOPICS_ADVCALC[128]` / `FORMULAS_ADVCALC[128]`）
- 配音：`manim_lessons/samples/audio_e128/`（zh-TW `-4%`、en `-4%`）
- 片長：中文 3:05、英文 2:15
- YouTube（私人）：中文 https://youtu.be/HmkCv_dKN4I ・ 英文 https://youtu.be/VI8nsTZI9NA

## 這一集在做什麼

(2.1)、(2.2) → 定向的圖冊 → Möbius 帶 → 正負卡 → 命題 2.1 → 定理 2.1 → (2.9) → (2.10) → (2.8) → (2.11) → 整理。

## 畫面上的例子與驗證

| 要驗的事 | 結果 |
|---|---|
| 五張平面的卡 | 行列式 1、−1、1/2、−1、1 |
| Möbius 帶 | 繞一圈 t 變成 −t |
| (x²+y²) dx∧dy 在單位圓盤 | 三張卡都是 π/2 |
| −y dx + x dy，三條路 | π/2、1、2 |
| d(xy + y)，同樣三條路 | 都是 1 |
| 曲面 (u, v, uv) 上三項 | 1/4、1/3、−1/3，總和 1/4 |
| 球面，四個 θ | Ω = ‖∂θ‖‖∂φ‖ = sin θ，總共 4π |

**書上沒有的例子：** 所有座標卡、路徑、曲面與數字；Möbius 帶用兩張卡的說明（書上只說不難證明）。

**書上的印錯：** **434 頁正卡的條件少了 det**；**438 頁 dθ、sin θ dφ 是 T*ₓ(S²) 的基底，書上漏了星號**，畫面上都有說明。
