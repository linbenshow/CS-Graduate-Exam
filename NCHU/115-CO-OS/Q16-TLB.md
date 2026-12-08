# Q16 TLB 命中率（TLB）

來源：中興115計組與作業系統甲組教學對話整理；本檔為重編筆記，非逐字原卷或官方詳解。未重新取得原卷的部分，選項與原文需核對。

## 英文題意
Single-level paging: memory access 100 ns, TLB access 20 ns; EAT less than 140 ns. Find required hit ratio.（題意整理）

## 中文重點與逐步講解
Hit=120 ns；miss=220 ns（查一次頁表再讀資料）。EAT=120H+220(1−H)=220−100H。EAT<140 → H>0.8。L 層頁表：EAT=T+M+(1−H)LM。

## 推導答案
嚴格 E：H>80%；80% 僅臨界值，可能預期 D。

## 常見陷阱
less than 不包含等於；若只允許整數百分比最低81%；假設循序查詢且無缺頁。

## 單字
|英文|中文|
|---|---|
|effective access time|有效存取時間|
|hit ratio|命中率|
|miss ratio|未命中率|
|less than|小於|
|respectively|分別地|
|one-level paging|單層分頁|

[返回索引](README.md)
