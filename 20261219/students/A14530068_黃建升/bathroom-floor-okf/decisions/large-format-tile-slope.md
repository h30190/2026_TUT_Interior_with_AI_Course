---
type: Decision Event
title: 大尺寸地磚與洩水坡度切割決策
description: 業主選用 60×60 cm 或更大尺寸石英磚時，在方形點狀落水頭產生對角線切割（信封式倒角）或改採單向洩水＋線性排水溝之現場決策。
tags: [現場決策, 大尺寸磁磚, 洩水切割, 線性排水, 浴室泥作]
status: stable
generated: { by: "assistant/antigravity", at: "2026-12-19T06:05:00Z" }
verified:
  - { by: "human:jason-huang", at: "2026-12-19T06:20:00Z" }
stale_after: "2027-06-30T00:00:00Z"
x-thesis-phase: "選材確認與貼磚放樣前"
x-thesis-trigger: "濕區地磚單邊尺寸 ≥ 45 cm 且設計採點狀中心落水頭"
x-thesis-bim-feasibility: "中（單向坡度與縫線易於 BIM 建模，信封式四面折板切割細部建模成本高）"
sources:
  - id: thesis-case-field
    resource: "碩士論文現場決策事件分類草案（黃建升整理）"
    title: 住宅浴室地坪泥作現場決策記錄
    author: "human:jason-huang"
    last_modified: "2026-12-19T00:00:00Z"
---

# 觸發情境

大尺寸地磚（如 60×60 cm、60×120 cm）視覺大器且填縫少，但在淋浴濕區若搭配傳統點狀落水頭，依 [浴室地坪洩水坡度基準](/standards/slope-gradient.md) 需四面往中心傾斜，平面剛性大磚無法同時貼合兩個不同斜率平面，強行整片鋪貼必然造成「磚角高低差（絆腳）」或「局部反坡積水」。[^thesis-case-field]

# 現場決策選項

1. **優先推薦：改採「靠牆線性排水溝＋單向平面洩水」**
   - 淋浴區只需單一平面向靠牆長條排水溝傾斜（1/50～1/60），大磚完全不需對角切線，平整度與美觀最佳。
   - 若原排水管不在靠牆側，需併同檢核 [排水落水頭位置與結構穿孔偏移衝突決策](/decisions/drain-pipe-offset-conflict.md)。
2. **替代方案 A：信封式對角線切割（Envelope Cut）**
   - 沿落水頭四角拉出 4 條對角線切割磁磚形成 4 個傾斜三角平面；須事先出磁磚分割圖給業主簽認，避免業主完工後質疑「為什麼好好的磚被切斜線」。
3. **替代方案 B：濕區改用小尺寸止滑磚（30×30 cm 或馬賽克）**
   - 乾區維持大磚、濕區改小磚以順應點狀洩水曲面，同時提升防滑係數。

# 與 BIM 承載的關係

- 在 BIM 中，單向斜板可直接以 `Slope Arrow` 表示（參見 [BIM 地坪坡度與降板深度參數定義](/bim/floor-slope-parameters.md)）；但信封式切割涉及多折線子元素（Modify Sub Elements）與現場師傅手感微調，屬 [隱性現場知識與 BIM 承載邊界](/bim/tacit-knowledge-boundary.md) 之典型案例。

[^thesis-case-field]: 住宅浴室地坪泥作現場決策記錄（論文架構示範）
