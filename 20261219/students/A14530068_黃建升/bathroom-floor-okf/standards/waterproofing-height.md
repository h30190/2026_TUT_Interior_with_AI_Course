---
type: Standard
title: 浴室防水層塗刷高度與試水驗收基準
description: 定義住宅浴室乾濕區防水層塗刷高度（濕區至少 180cm、乾區至少 120cm）、陰陽角不織布補強及 48 小時滿水試驗驗收標準。
tags: [浴室泥作, 防水工程, 試水驗收, 施工基準]
status: stable
generated: { by: "assistant/antigravity", at: "2026-12-19T06:00:00Z" }
verified:
  - { by: "human:jason-huang", at: "2026-12-19T06:15:00Z" }
stale_after: "2027-12-31T00:00:00Z"
x-thesis-phase: "防水施作與試水驗收"
x-thesis-trade: "泥作／防水"
sources:
  - id: qiyun-field-sop
    resource: "氣韻居所住宅室內裝修工務巡檢實務經驗（黃建升設計師整理）"
    title: 氣韻居所工務標準作業原則
    author: "human:jason-huang"
    last_modified: "2026-12-19T00:00:00Z"
  - id: building-waterproof-guide
    resource: "台灣住宅室內裝修泥作防水常見施工規範彙編（論文文獻待補正式出處）"
    title: 住宅濕區防水施工指引
    author: "team:interior-construction-practice"
    last_modified: "2026-01-01T00:00:00Z"
---

# 規範摘要

浴室地坪與牆面防水為防止樓下漏水與門框壁癌之第一道防線，所有住宅浴室翻修皆應遵循本基準（已全面取代舊式 [傳統單層水泥砂漿防水做法](/standards/legacy-single-layer-cement.md)）。[^qiyun-field-sop]

## 關鍵控制指標

| 項目 | 基準要求 | 驗收紀錄方式 |
| :--- | :--- | :--- |
| 淋浴濕區牆面防水高度 | 至少施作至完成面以上 **180 cm**（建議至頂或 200 cm） | 捲尺入鏡拍照留存 |
| 乾區牆面防水高度 | 至少施作至完成面以上 **120 cm**（洗手台與馬桶周邊） | 捲尺入鏡拍照留存 |
| 管邊與牆地陰角補強 | 管周彈性填縫＋牆地交接處貼抗裂網／不織布補強 | 塗刷前中後分層拍照 |
| 施作層數與養護 | 彈性水泥（或聚脲／樹脂防水材）至少交叉塗刷 2～3 道 | 每道乾燥時間確認 |
| 蓄水試水試驗 | 封堵排水孔蓄水深度 3～5 cm，持續 **48 小時** 觀察水位與樓下天花 | 記號筆標註水位拍照 |

## 關聯基準與 BIM 對應

- 防水塗刷前必須先完成 [門檻止水墩與斷水基準](/standards/threshold-waterstop.md)，確保止水墩與結構地坪一體包覆防水層。[^building-waterproof-guide]
- 防水層高度與試水紀錄在 BIM 模型中的表達限制，詳見 [防水層與驗收屬性之 BIM 承載邊界](/bim/waterproof-layer-encoding.md)。
- 試水完成且無滲漏後，方可進行 [浴室地坪洩水坡度基準](/standards/slope-gradient.md) 之後續泥作保護層與貼磚工序。

[^qiyun-field-sop]: 氣韻居所工務標準作業原則（初審示範，待補正式論文訪談編號）
[^building-waterproof-guide]: 住宅濕區防水施工指引（待補正式規範條號與文獻引用）
