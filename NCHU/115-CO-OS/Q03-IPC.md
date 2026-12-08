# Q3 IPC 與效能（IPC）

來源：中興115計組與作業系統甲組教學對話整理；本檔為重編筆記，非逐字原卷或官方詳解。未重新取得原卷的部分，選項與原文需核對。

## 英文題意
Which statement about IPC is incorrect?（題意整理）

## 中文重點與逐步講解
IPC=IC/cycles；CPI=cycles/IC；CPU time=IC×CPI×cycle time。Cache miss、control hazards 可能降低 IPC；不同微架構可有不同 IPC。

## 推導答案
預期 B：增加管線階段可增加 IPC；can 的措辭有歧義。

## 常見陷阱
管線變深通常改善時脈頻率，不保證 IPC；不可把兩者混為一談。

## 單字
|英文|中文|
|---|---|
|IPC|每週期指令數|
|CPI|每指令週期數|
|throughput|吞吐量|
|latency|延遲|

[返回索引](README.md)
