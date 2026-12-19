---
type: Skill
title: 執行浴室洩水高差檢核技能
description: 指導工務人員或 AI 助理如何代入實測參數執行浴室洩水高差驗算，並以確定性程式核對計算結果。
tags: [技能, 洩水驗算, 檢核流程]
status: stable
generated: { by: "assistant/antigravity", at: "2026-12-19T06:12:00Z" }
verified:
  - { by: "human:jason-huang", at: "2026-12-19T06:25:00Z" }
---

# 執行步驟

1. 先量測現場 4 個數值（皆以公分 cm 或比例分母表示）：
   - `max_distance_cm`：最遠點至落水頭之水平距離（例如 150 cm）
   - `slope_denominator`：洩水坡度分母（依 [浴室地坪洩水坡度基準](/standards/slope-gradient.md)，濕區建議填 `50` 或 `60`，乾區填 `100`）
   - `min_base_and_tile_cm`：最低點所需打底保護層＋益膠泥＋磁磚厚度（一般約 `3.5`～`4.5` cm）
   - `available_drop_cm`：實測既有結構降板可用深度（例如 `8.0` cm 或老屋僅 `5.0` cm）
2. 執行驗算腳本 [`slope-attester.py`](/references/slope-attester.py) 對應 [浴室洩水高差與降板餘裕驗算](/computations/drainage-height-drop.md) 產出 JSON 收據（Receipt）。
3. 依據回傳的 `verdict`（`PASS` 或 `INSUFFICIENT_DROP`）決定直接放樣，或轉入 [結構降板深度不足之打底與高差決策](/decisions/insufficient-slab-drop.md)。

# 指令範例

```bash
python references/slope-attester.py --distance 150 --slope-denom 50 --base 4.0 --drop 8.0
```
