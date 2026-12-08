# Q1 管線深度（Pipeline-Depth）

來源：中興115計組與作業系統甲組教學對話整理；本檔為重編筆記，非逐字原卷或官方詳解。未重新取得原卷的部分，選項與原文需核對。

## 英文題意
Which metric usually does not increase when pipeline depth is doubled?（題意整理）

## 中文重點與逐步講解
管線切細通常縮短 cycle time、提高 clock rate，但增加暫存器成本與分支預測失敗代價。IPC 不一定提高。

## 推導答案
A：Cycle Time（推導）

## 常見陷阱
Cycle time 是時間，cycle count 是週期數；latency 與 throughput 不同。

## 單字
|英文|中文|
|---|---|
|pipeline|管線|
|depth|深度|
|cycle time|時脈週期時間|
|forwarding|轉送|
|branch misprediction|分支預測錯誤|

[返回索引](README.md)
