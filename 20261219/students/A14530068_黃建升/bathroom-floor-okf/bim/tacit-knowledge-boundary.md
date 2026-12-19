---
type: BIM Feasibility
title: 【草稿】隱性現場決策知識與 BIM 承載邊界分析
description: 整理住宅浴室地坪泥作現場決策知識中「BIM 可直接承載」、「BIM 僅能部分屬性化」與「應由 OKF 知識包互補承載」之三層分類模型（待補實地訪談驗證）。
tags: [BIM可行性, 隱性知識, OKF互補, 碩士論文, 草稿]
status: draft
generated: { by: "assistant/antigravity", at: "2026-12-19T06:12:00Z" }
x-thesis-note: "刻意維持 draft 且未加 verified，作為 OKF v0.3『unverified（未驗證草稿）』信任等級示範，待論文專家訪談完成後由 human:jason-huang 簽核升等。"
---

# 核心研究命題：BIM 不是萬能容器，BIM ＋ OKF 才是完整解

本文件為碩士論文〈住宅浴室地坪泥作之現場決策知識與 BIM 承載可行性〉之核心分析草稿（目前為 `draft` / `unverified` 狀態，待補齊現場工班與設計師訪談實證後再行簽核）。

## 現場決策知識之三層承載可行性分類

| 知識層級 | 典型案例 | BIM 承載可行性 | 最佳承載分工 |
| :--- | :--- | :--- | :--- |
| **第一層：顯性幾何與數值規則** | 降板淨深、洩水坡度比例、落水頭座標 | **高** | 直接寫入 [BIM 地坪坡度與降板深度參數](/bim/floor-slope-parameters.md)，連動 [洩水高差可驗證計算](/computations/drainage-height-drop.md) |
| **第二層：半結構化檢核與工序條件** | 防水塗刷高度、48 小時試水紀錄、信封式磁磚分割選擇 | **中** | BIM 存結果屬性（見 [防水層承載邊界](/bim/waterproof-layer-encoding.md)），OKF 存判斷脈絡與工序先後 |
| **第三層：高情境隱性決策與權衡** | [降板不足時與業主的門檻高差妥協](/decisions/insufficient-slab-drop.md)、[大磚切割美感溝通](/decisions/large-format-tile-slope.md)、[無障礙平接 vs 溢水風險權衡](/decisions/wet-dry-curb-vs-barrier-free.md) | **低** | **不強行塞進 BIM**，改以 OKF 知識包記錄觸發情境、權衡選項、來源出處與人類簽核狀態，讓工務 AI 與設計師隨時調閱 |

## 下一步論文實證待補項目

- [ ] 補入 3～5 位資深泥作師傅與室內設計工務之半結構訪談案例編號（寫入 `sources` 欄位）。
- [ ] 完成專家效度確認後，由 `human:jason-huang` 加上 `verified` 時間戳記並將 `status` 改為 `stable`。
