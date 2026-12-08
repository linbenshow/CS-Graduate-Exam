# Q6 快取同調（MESI）

來源：中興115計組與作業系統甲組教學對話整理；本檔為重編筆記，非逐字原卷或官方詳解。未重新取得原卷的部分，選項與原文需核對。

## 英文題意
Multiple cores hold a shared cache line; Core 0 writes to it. What happens?（題意整理）

## 中文重點與逐步講解
M=Modified，已修改且獨占；E=Exclusive，乾淨獨占；S=Shared，乾淨共享；I=Invalid，無效。S→M 時使其他副本失效。例：各核心 X=10，Core0 寫20，Core0 為 M，其餘 I，RAM 可能仍10。

## 推導答案
A：Core0 M，其餘 I

## 常見陷阱
同調不等於 RAM 永遠最新；需由協定供應最新資料。

## 單字
|英文|中文|
|---|---|
|cache coherence|快取同調|
|modified|已修改|
|exclusive|獨占|
|shared|共享|
|invalid|無效|

[返回索引](README.md)
