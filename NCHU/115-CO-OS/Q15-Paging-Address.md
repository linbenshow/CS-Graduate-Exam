# Q15 分頁位址計算（Paging-Address）

來源：中興115計組與作業系統甲組教學對話整理；本檔為重編筆記，非逐字原卷或官方詳解。未重新取得原卷的部分，選項與原文需核對。

## 英文題意
32-bit virtual address, 4KB page size, byte-addressable; maximum physical memory 32GB. Find pages, physical address bits, frames.（題意整理）

## 中文重點與逐步講解
4KB=2^12 B，32GB=2^35 B。VPN=32−12=20 bits；PFN=35−12=23 bits；offset=12 bits。Pages=2^20；Frames=2^23；physical address=35 bits。

## 推導答案
B(23) 可能是預期位元數；若問 frame 數量，2^23，嚴格可能 E。

## 常見陷阱
位元數與數量不同。byte-addressable 每位址對應1 byte；二進位容量慣例。

## 單字
|英文|中文|
|---|---|
|byte-addressable|位元組定址|
|page|頁面|
|frame|頁框|
|page size|頁面大小|
|address space|位址空間|
|at most|至多|
|maximum|最大值|

[返回索引](README.md)
