---
type: Attested Computation
title: 浴室洩水高差與降板餘裕驗算
description: 根據實測最遠排水距離、洩水坡度比例與最低打底貼磚厚度，計算所需垂直總厚度並檢核既有結構降板深度是否足夠。
tags: [可驗證計算, 洩水坡度, 降板檢核, 浴室泥作]
status: stable
runtime: python
parameters:
  - { name: max_distance_cm, type: number, required: true }
  - { name: slope_denominator, type: number, required: true }
  - { name: min_base_and_tile_cm, type: number, required: true }
  - { name: available_drop_cm, type: number, required: true }
executor:
  resource: /references/run-slope-check.md
  receipt: [inputs, slope_drop_cm, min_required_cm, margin_cm, verdict]
attester:
  resource: /references/slope-attester.py
generated: { by: "assistant/antigravity", at: "2026-12-19T06:12:00Z" }
verified:
  - { by: "human:jason-huang", at: "2026-12-19T06:25:00Z" }
stale_after: "2027-12-31T00:00:00Z"
sources:
  - id: slope-std
    resource: /standards/slope-gradient.md
    title: 浴室地坪洩水坡度基準
    author: "human:jason-huang"
    last_modified: "2026-12-19T00:00:00Z"
  - id: bim-params
    resource: /bim/floor-slope-parameters.md
    title: BIM 地坪坡度與降板深度參數定義
    author: "human:jason-huang"
    last_modified: "2026-12-19T00:00:00Z"
---

# 適用說明

本計算用於避免現場估算降板空間時憑感覺漏算高差。AI 助理僅能填入四個實測參數，不可自行改寫下方公式；執行後須由確定性驗算器 [`/references/slope-attester.py`](/references/slope-attester.py) 複核。[^slope-std]

參數對應至 [BIM 地坪坡度與降板深度參數定義](/bim/floor-slope-parameters.md)（`QYL_MaxDrainPath`、`QYL_WetZoneSlope`、`QYL_SlabDropDepth`）。[^bim-params]

# Computation

```python
def compute_bathroom_drainage_margin(
    max_distance_cm: float,
    slope_denominator: float,
    min_base_and_tile_cm: float,
    available_drop_cm: float,
) -> dict:
    """核准版浴室地坪洩水高差與降板餘裕計算公式（OKF v0.3）。"""
    if max_distance_cm <= 0 or slope_denominator <= 0:
        raise ValueError("max_distance_cm 與 slope_denominator 必須大於 0")
    slope_drop_cm = round(max_distance_cm / slope_denominator, 2)
    min_required_cm = round(min_base_and_tile_cm + slope_drop_cm, 2)
    margin_cm = round(available_drop_cm - min_required_cm, 2)
    verdict = "PASS" if margin_cm >= 0 else "INSUFFICIENT_DROP"
    return {
        "slope_drop_cm": slope_drop_cm,
        "min_required_cm": min_required_cm,
        "margin_cm": margin_cm,
        "verdict": verdict,
    }
```

# 結果判讀

- **`PASS`（`margin_cm >= 0`）**：現場降板深度足夠，可依 [浴室地坪洩水坡度基準](/standards/slope-gradient.md) 正常放樣打底。
- **`INSUFFICIENT_DROP`（`margin_cm < 0`）**：降板深度不足，必須立即觸發 [結構降板深度不足之打底與高差決策](/decisions/insufficient-slab-drop.md) 或 [無障礙平接 vs 止水檔水權衡決策](/decisions/wet-dry-curb-vs-barrier-free.md)。

[^slope-std]: 浴室地坪洩水坡度基準
[^bim-params]: BIM 地坪坡度與降板深度參數定義
