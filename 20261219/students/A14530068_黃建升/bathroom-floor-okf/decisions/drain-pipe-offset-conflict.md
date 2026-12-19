---
type: Decision Event
title: 排水落水頭位置與結構穿孔偏移衝突決策
description: 拆除後發現原始排水管位與設計落水點偏移，決定採地坪墊高斜接、洗洞改管（須經管委會與樓下同意）或改用線性長條排水槽覆蓋之決策邏輯。
tags: [現場決策, 排水管位, 落水頭, 管線衝突, 浴室泥作]
status: stable
generated: { by: "assistant/antigravity", at: "2026-12-19T06:05:00Z" }
verified:
  - { by: "human:jason-huang", at: "2026-12-19T06:20:00Z" }
stale_after: "2027-06-30T00:00:00Z"
x-thesis-phase: "水電配管與泥作打底交接"
x-thesis-trigger: "設計圖落水頭座標與結構樓板原貫穿孔中心距 > 10 cm"
x-thesis-bim-feasibility: "高（管線座標與碰撞可由 BIM MEP 偵測，但樓下產權協商屬非幾何條件）"
sources:
  - id: thesis-case-field
    resource: "碩士論文現場決策事件分類草案（黃建升整理）"
    title: 住宅浴室地坪泥作現場決策記錄
    author: "human:jason-huang"
    last_modified: "2026-12-19T00:00:00Z"
---

# 觸發情境

實務上多數住宅浴室裝修於拆除後才看得到原排水支管真實位置，常發生設計圖上的落水頭位置（例如淋浴區角落或洗手台正下方）與原樓板穿孔位置偏移，導致無法直落排水。[^thesis-case-field]

# 決策方案矩陣

| 方案 | 適用條件 | 風險與限制 |
| :--- | :--- | :--- |
| **A. 改用長條形線性排水槽覆蓋** | 偏移距離在 15～40 cm 內，且落水位置可納於排水槽長度範圍 | 單價略高、需確認槽體深度是否受限於 [降板深度不足決策](/decisions/insufficient-slab-drop.md) |
| **B. 結構面上橫向斜接改管（墊高）** | 具足夠降板深度（通常需 ≥ 8～10 cm 以容納 2 吋管＋1/100 管坡＋保護層） | 若墊高過度會造成浴室門檻過高；管周務必落實 [防水層補強基準](/standards/waterproofing-height.md) |
| **C. 重新洗洞改管（樓下吊管）** | 取得樓下屋主書面同意、確認避開結構主筋與樑位 | 協調成本高、涉公共安全與結構風險，非必要不列首選 |
| **D. 順應原管位微調設計配置** | 偏移對使用動線影響小 | 需即時更新施工圖與 [地坪洩水坡度基準](/standards/slope-gradient.md) 放樣點 |

# BIM 承載與資料更新

- 管位確認後，應同步回寫至 [BIM 地坪坡度與降板深度參數定義](/bim/floor-slope-parameters.md) 中的 `Drain_Point_XY` 與 `Min_Floor_Slope_Origin`，避免後續磁磚分割圖與現場脫節。

[^thesis-case-field]: 住宅浴室地坪泥作現場決策記錄（論文架構示範）
