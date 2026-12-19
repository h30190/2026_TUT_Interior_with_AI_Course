---
type: Standard
title: 門檻止水墩與乾濕區斷水基準
description: 規範浴室入口門檻與淋浴區門檻下方止水墩之先期埋設、防水包覆與防毛細虹吸滲水施作順序。
tags: [浴室泥作, 止水墩, 斷水, 防虹吸]
status: stable
generated: { by: "assistant/antigravity", at: "2026-12-19T06:00:00Z" }
verified:
  - { by: "human:jason-huang", at: "2026-12-19T06:15:00Z" }
stale_after: "2027-12-31T00:00:00Z"
x-thesis-phase: "防水前基礎修整"
x-thesis-trade: "泥作"
sources:
  - id: qiyun-field-sop
    resource: "氣韻居所住宅室內裝修工務巡檢實務經驗（黃建升設計師整理）"
    title: 氣韻居所工務標準作業原則
    author: "human:jason-huang"
    last_modified: "2026-12-19T00:00:00Z"
---

# 核心原則：先立止水墩、再塗防水層

浴室入口外部木地板隆起或牆角壁癌，最常見原因是泥作打底砂漿層透過毛細現象將水氣從門檻下方滲出至乾區或走道。[^qiyun-field-sop]

## 施作檢核重點

1. **止水墩位置與結合**：於原始結構地坪清潔後，在門檻下方直接以水泥砂漿混防水劑（或 L 型不鏽鋼止水條／人造石止水墩）立起斷水線，切斷打底層毛細通路。
2. **一體防水包覆**：止水墩必須在 [浴室防水層塗刷高度與試水驗收基準](/standards/waterproofing-height.md) 施作之前完成，讓彈性防水層完整覆蓋止水墩頂面與兩側，不可貼完磚才用矽利康補黏門檻。
3. **完成面高差控制**：一般住宅建議浴室乾區完成面低於室外走道 1～2 cm；若因業主高齡化需求採平接無門檻設計，須轉入 [無障礙平接 vs 止水檔水權衡決策](/decisions/wet-dry-curb-vs-barrier-free.md)。

## 關聯決策與 BIM 邊界

- 若原結構降板深度不足導致門檻過高或無法做足止水墩高度，參見 [結構降板深度不足之打底與高差決策](/decisions/insufficient-slab-drop.md)。
- 止水墩與防水包覆之工序先後（Sequence），在靜態 BIM 幾何中不易直接檢核，詳見 [防水層與驗收屬性之 BIM 承載邊界](/bim/waterproof-layer-encoding.md)。

[^qiyun-field-sop]: 氣韻居所工務標準作業原則（初審示範）
