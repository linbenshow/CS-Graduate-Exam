# Q18 快取寫入策略（Cache-Write-Policy）

來源：中興115計組與作業系統甲組教學對話整理；本檔為重編筆記，非逐字原卷或官方詳解。未重新取得原卷的部分，選項與原文需核對。

## 英文題意
List two write-hit policies, two write-miss policies; which combination provides stronger data consistency?（題意整理）

## 中文重點與逐步講解
|策略|情況|運作|
|---|---|---|
|WT|Hit|寫入傳往下層|
|WB|Hit|先改 cache，dirty 時再寫回|
|WA|Miss|配置 block 再寫|
|NWA|Miss|繞過 cache 寫下層|

常見 WT+NWA 偏向一致性，WB+WA 偏向降低寫入流量。反覆改同一 block 四次，WT 通常四次下層寫請求，WB 在無中途寫回時可一次。

## 推導答案
(a) WT/WB (b) WA/NWA (c) WT+NWA 為常見答案。

## 常見陷阱
WT+WA 同樣傳遞寫入；多核心同調另需 MESI 等協定。Hit 決定何時傳遞，Miss 決定是否配置。

## 單字
|英文|中文|
|---|---|
|write through|直寫法|
|write back|寫回法|
|write allocate|寫入配置|
|no write allocate|不寫入配置|
|data consistency|資料一致性|
|evict|淘汰|
|bypass|繞過|
|write buffer|寫入緩衝器|

[返回索引](README.md)
