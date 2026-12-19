---
type: Decision Event
title: 結構降板深度不足之打底與高差決策
description: 老屋拆除見底後發現結構樓板降板不足（或未降板）時，決定打底最小厚度、洩水坡度調整與門檻高差補償之現場決策規則。
tags: [現場決策, 降板不足, 地坪高差, 老屋翻修, 浴室泥作]
status: stable
generated: { by: "assistant/antigravity", at: "2026-12-19T06:05:00Z" }
verified:
  - { by: "human:jason-huang", at: "2026-12-19T06:20:00Z" }
stale_after: "2027-06-30T00:00:00Z"
x-thesis-phase: "拆除見底後放樣與水電配管前"
x-thesis-trigger: "實測結構板面至室外完成面淨深 < 所需管徑＋保護層＋洩水高差"
x-thesis-bim-feasibility: "中（幾何高差可參數化檢核，但現場墊高與業主接受度需人工決策）"
sources:
  - id: thesis-case-field
    resource: "碩士論文現場決策事件分類草案（黃建升整理）"
    title: 住宅浴室地坪泥作現場決策記錄
    author: "human:jason-huang"
    last_modified: "2026-12-19T00:00:00Z"
---

# 觸發情境

老屋或既有大樓浴室打除至結構層後，經常發現現場結構板面高程不平，或原建商並未預留足夠降板深度（常見僅剩 4～6 cm），若照原圖面施作 [浴室地坪洩水坡度基準](/standards/slope-gradient.md) 與給排水管配置，浴室完成面將高於或齊平室外走道。[^thesis-case-field]

# 決策判斷步驟

1. **先跑核准高差驗算**：以現場實測最大排水距離代入 [浴室洩水高差與降板餘裕驗算](/computations/drainage-height-drop.md)，確認最少需要的垂直厚度（`min_required_cm`）。
2. **判斷缺口幅度**：
   - **缺口 ≤ 1.5 cm**：優先調整為線性排水或縮短單向洩水路徑，並以薄層益膠泥貼磚壓縮完成面厚度，維持室外低於室內不溢水。
   - **缺口 1.5 ～ 3.5 cm**：評估提高入口 [門檻止水墩](/standards/threshold-waterstop.md) 高度，或與業主協商調整室外相鄰區域地坪高程（需同步檢核大門與房門門扇淨高）。
   - **缺口 > 3.5 cm（且含管線爬坡需求）**：檢核是否改採壁排／墊高局部馬桶區，並啟動設計變更確認單，切忌盲目削薄結構保護層或減緩濕區坡度低於 1/80。

# BIM 承載可行性評析

- **可由 BIM 承載**：依據實測點雲或雷射高程更新後，[BIM 地坪坡度與降板深度參數定義](/bim/floor-slope-parameters.md) 可自動算得淨深是否小於門檻值並亮紅燈警示。
- **需由 OKF 與人工補足**：不同替代方案對業主美觀、預算、工期與樓下管線權屬的綜合權衡，屬於 [隱性現場知識與 BIM 承載邊界](/bim/tacit-knowledge-boundary.md) 中無法單靠 BIM 參數決定之範圍。

[^thesis-case-field]: 住宅浴室地坪泥作現場決策記錄（論文架構示範，待填入實證案例編號）
