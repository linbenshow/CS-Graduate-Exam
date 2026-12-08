# Q10 頁表（Page-Table）

來源：中興115計組與作業系統甲組教學對話整理；本檔為重編筆記，非逐字原卷或官方詳解。未重新取得原卷的部分，選項與原文需核對。

## 英文題意
Which statements about page tables are true?（題意整理）

## 中文重點與逐步講解
每個行程通常有自己的虛擬位址空間；頁表由核心管理。PTE 可代表未駐留或無效頁面。多層頁表可不配置未用區域；inverted page table 以實體頁框為項目，並非反轉位元。VA=VPN×S+offset；PA=PFN×S+offset。

## 推導答案
A、D（推導）

## 常見陷阱
Offset 不變；libc 不是頁表管理者。32-bit、4KiB、4-byte PTE 的平面頁表大小 4MiB。

## 單字
|英文|中文|
|---|---|
|page table|頁表|
|PTE|頁表項目|
|virtual address|虛擬位址|
|physical address|實體位址|
|inverted page table|反向頁表|
|offset|偏移量|
|MMU|記憶體管理單元|

[返回索引](README.md)
