---
type: Standard
title: 浴室地坪洩水坡度基準
description: 規範住宅浴室淋浴濕區（1/50～1/60）與乾區（1/100）之地坪洩水坡度、落水頭最低點定位與泥作打底厚度基準。
tags: [浴室泥作, 洩水坡度, 地坪高程, 施工基準]
status: stable
generated: { by: "assistant/antigravity", at: "2026-12-19T06:00:00Z" }
verified:
  - { by: "human:jason-huang", at: "2026-12-19T06:15:00Z" }
stale_after: "2027-12-31T00:00:00Z"
x-thesis-phase: "泥作打底與貼磚放樣"
x-thesis-trade: "泥作"
sources:
  - id: qiyun-field-sop
    resource: "氣韻居所住宅室內裝修工務巡檢實務經驗（黃建升設計師整理）"
    title: 氣韻居所工務標準作業原則
    author: "human:jason-huang"
    last_modified: "2026-12-19T00:00:00Z"
---

# 洩水坡度標準值

地坪洩水坡度決定浴室是否積水發霉，過緩易積水、過陡則影響站立舒適度與門片／玻璃門收尾。[^qiyun-field-sop]

| 區域 | 建議洩水坡度 | 換算每公尺高差 | 備註 |
| :--- | :--- | :--- | :--- |
| 淋浴濕區 | **1/50 ～ 1/60**（約 1.67%～2.0%） | 1.67 ～ 2.0 cm / m | 需優先向主落水頭或線性排水槽集中 |
| 乾區地坪 | **1/100**（1.0%） | 1.0 cm / m | 避免洗臉台下方或馬桶後方積水 |
| 門檻／乾濕交界 | 濕區完成面低於乾區 **1.5 ～ 2.0 cm** | — | 搭配 [門檻止水墩](/standards/threshold-waterstop.md) 或無障礙溝槽處理 |

## 必須執行之可驗證計算

現場評估降板空間與最大排水距離所需高差時，AI 與工務人員必須調用核准公式 [浴室洩水高差與降板餘裕驗算](/computations/drainage-height-drop.md)，不可自行心算或任意改動係數。

## 常見現場衝突與 BIM 關聯

- 當原始樓板降板深度不足時，請檢視決策 [結構降板深度不足之打底與高差決策](/decisions/insufficient-slab-drop.md)。
- 當業主選用 60×60 cm 以上大尺寸磁磚時，坡度折線與排水形式調整詳見 [大尺寸地磚與洩水坡度切割決策](/decisions/large-format-tile-slope.md)。
- 對應至 BIM 軟體之坡度與高程參數欄位，請參考 [BIM 地坪坡度與降板深度參數定義](/bim/floor-slope-parameters.md)。

[^qiyun-field-sop]: 氣韻居所工務標準作業原則（初審示範）
