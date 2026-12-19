---
type: BIM Parameter
title: BIM 地坪坡度與降板深度參數定義
description: 整理住宅浴室地坪泥作中最具「高承載可行性」的幾何與數值參數，可直接建置於 Revit Floor / IFC Pset 屬性表中供自動檢核。
tags: [BIM承載, 參數化, 地坪高程, IFC, 碩士論文]
status: stable
generated: { by: "assistant/antigravity", at: "2026-12-19T06:10:00Z" }
verified:
  - { by: "human:jason-huang", at: "2026-12-19T06:22:00Z" }
stale_after: "2027-06-30T00:00:00Z"
x-thesis-bim-feasibility: "高（可直接透過 BIM 幾何與共用參數承載並連動檢核）"
sources:
  - id: thesis-bim-schema
    resource: "碩士論文 BIM 承載參數分類草案（黃建升整理）"
    title: 浴室地坪泥作 BIM 參數映射表
    author: "human:jason-huang"
    last_modified: "2026-12-19T00:00:00Z"
---

# Schema：建議 BIM 共用參數（Shared Parameters / IFC Pset）

下列幾何與數量型參數具備高度結構化特性，適合直接放進 BIM 地坪物件（如 Revit `Floor` 或 `IfcSlab` / `IfcCovering`）承載：[^thesis-bim-schema]

| 參數代碼 | 型別 | 單位 | 對應現場意義 | 承載可行性 |
| :--- | :--- | :--- | :--- | :--- |
| `QYL_SlabDropDepth` | Length | cm | 室外完成面至浴室原結構板面之實測降板淨深 | 高 |
| `QYL_WetZoneSlope` | Slope | 比例 (1/N) | 淋浴濕區洩水坡度（對應 [洩水坡度基準](/standards/slope-gradient.md)） | 高 |
| `QYL_DryZoneSlope` | Slope | 比例 (1/N) | 乾區洩水坡度（1/100） | 高 |
| `QYL_MaxDrainPath` | Length | cm | 濕區最遠角至落水頭／排水槽之水平距離 | 高 |
| `QYL_DrainType` | Text | — | 落水形式（`Point_Drain` / `Linear_Trench`） | 高 |
| `QYL_DrainPointXY` | Coordinate | cm | 現場實測樓板穿孔排水管中心座標 | 高 |
| `QYL_ThresholdDrop` | Length | cm | 室外走道與浴室完成面高差（0 表示無障礙平接） | 高 |

# 與決策事件及檢核公式之連動

- 當工地實測更新 `QYL_SlabDropDepth` 與 `QYL_MaxDrainPath` 後，應交由 [浴室洩水高差與降板餘裕驗算](/computations/drainage-height-drop.md) 判斷是否觸發 [結構降板深度不足之打底與高差決策](/decisions/insufficient-slab-drop.md)。
- 當現場確認排水孔位置偏移時，應同步更新 `QYL_DrainPointXY` 與 `QYL_DrainType`，詳見 [排水落水頭位置與結構穿孔偏移衝突決策](/decisions/drain-pipe-offset-conflict.md)。
- 對於無法單純以數值欄位表達之師傅手感與美學權衡，詳見 [隱性現場決策知識與 BIM 承載邊界分析](/bim/tacit-knowledge-boundary.md)。

[^thesis-bim-schema]: 浴室地坪泥作 BIM 參數映射表（論文架構示範）
