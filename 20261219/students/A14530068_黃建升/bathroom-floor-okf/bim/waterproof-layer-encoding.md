---
type: BIM Parameter
title: 防水層與驗收屬性之 BIM 承載邊界
description: 評估浴室防水塗刷高度、不織布補強、止水墩工序先後與 48 小時試水驗收紀錄在 BIM 模型中的表達方式與實務限制。
tags: [BIM承載, 防水屬性, 施工工序, 驗收紀錄, 碩士論文]
status: stable
generated: { by: "assistant/antigravity", at: "2026-12-19T06:10:00Z" }
verified:
  - { by: "human:jason-huang", at: "2026-12-19T06:22:00Z" }
stale_after: "2027-06-30T00:00:00Z"
x-thesis-bim-feasibility: "中（高度與試水結果可記為文字屬性，但薄層幾何與施作工序先後不適合硬建模）"
sources:
  - id: thesis-bim-schema
    resource: "碩士論文 BIM 承載參數分類草案（黃建升整理）"
    title: 浴室地坪泥作 BIM 參數映射表
    author: "human:jason-huang"
    last_modified: "2026-12-19T00:00:00Z"
---

# 為什麼防水層是 BIM 承載的「灰區」？

浴室防水層實際厚度僅約 1～2 mm，若在 BIM 中硬建實體幾何薄膜，不僅建模耗時且對現場工班無助益；但若完全不記，又會漏掉 [浴室防水層塗刷高度與試水驗收基準](/standards/waterproofing-height.md) 與 [門檻止水墩與斷水基準](/standards/threshold-waterstop.md) 之核心檢核資訊。[^thesis-bim-schema]

# 建議承載策略：非幾何屬性（Non-Geometric Properties）＋ 外部 OKF 連結

| 資訊項目 | 適合進 BIM 嗎？ | 建議承載方式 |
| :--- | :--- | :--- |
| 濕區／乾區防水塗刷目標高度（180 / 120 cm） | **可（屬性）** | 寫入牆面／空間物件屬性 `QYL_WaterproofHeight_cm` |
| 48 小時試水驗收狀態與照片連結 | **可（屬性＋URL）** | 寫入 `QYL_FloodTestPassed`（布林值）與驗收照片紀錄連結 |
| 「先立止水墩、再塗防水」之工序先後邏輯 | **不適合單靠 BIM** | 轉由 OKF 規範文件描述並由工務 AI 於巡檢前主動提醒 |
| 管邊彈性填縫與陰角不織布手感品質 | **不適合進 BIM** | 屬現場隱性品質控管，詳見 [隱性現場決策知識與 BIM 承載邊界分析](/bim/tacit-knowledge-boundary.md) |

[^thesis-bim-schema]: 浴室地坪泥作 BIM 參數映射表（論文架構示範）
