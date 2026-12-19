---
type: Decision Event
title: 無障礙平接 vs 止水檔水權衡決策
description: 面對高齡友善或輪椅進出之無門檻平接需求，評估採降階微斜坡、入口截水溝或加高外側擋水之現場泥作權衡決策。
tags: [現場決策, 無障礙設計, 止水, 乾濕分離, 浴室泥作]
status: stable
generated: { by: "assistant/antigravity", at: "2026-12-19T06:05:00Z" }
verified:
  - { by: "human:jason-huang", at: "2026-12-19T06:20:00Z" }
stale_after: "2027-06-30T00:00:00Z"
x-thesis-phase: "設計定案與泥作放樣前"
x-thesis-trigger: "業主要求取消浴室門檻（零高差／無障礙平接）"
x-thesis-bim-feasibility: "低～中（高差幾何可驗算，但使用習慣與滲水風險溝通屬設計決策知識）"
sources:
  - id: thesis-case-field
    resource: "碩士論文現場決策事件分類草案（黃建升整理）"
    title: 住宅浴室地坪泥作現場決策記錄
    author: "human:jason-huang"
    last_modified: "2026-12-19T00:00:00Z"
---

# 觸發情境

高齡住宅或現代極簡風格常要求浴室入口或淋浴區「取消凸起門檻」以利輪椅推入與防絆倒；但取消凸起門檻後，若未配合正確泥作構造，極易發生淋浴溢水至乾區或走道木地板受潮。[^thesis-case-field]

# 現場決策對策

1. **結構底層仍須保留「隱藏式斷水線」**：即使表面平接無凸起門檻，打底層下方仍須依 [門檻止水墩與斷水基準](/standards/threshold-waterstop.md) 施作隱藏式止水條與防水翻折，切斷砂漿層毛細滲水。
2. **入口增設橫向截水溝（Trench Drain）**：於浴室門內側或淋浴區邊界設置 5～8 cm 寬不鏽鋼截水溝，攔截溢流水分；前提須通過 [浴室洩水高差與降板餘裕驗算](/computations/drainage-height-drop.md) 確認降板深度足以埋設槽體。
3. **乾區加長微坡度緩衝**：若無截水溝空間，則以緩坡（1/80～1/100）往淋浴側收水，並向業主明確說明淋浴水壓與止水膠條維護條件。

# 關聯文件

- 若同時遇到既有建築降板不足，需先檢核 [結構降板深度不足之打底與高差決策](/decisions/insufficient-slab-drop.md)。
- 關於此類「使用情境 × 構造妥協」知識能否完全寫進 BIM 模型，詳見 [隱性現場知識與 BIM 承載邊界](/bim/tacit-knowledge-boundary.md)。

[^thesis-case-field]: 住宅浴室地坪泥作現場決策記錄（論文架構示範）
