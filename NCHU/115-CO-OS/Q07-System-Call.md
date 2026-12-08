# Q7 系統呼叫（System-Call）

來源：中興115計組與作業系統甲組教學對話整理；本檔為重編筆記，非逐字原卷或官方詳解。未重新取得原卷的部分，選項與原文需核對。

## 英文題意
Which operations involve system calls: reading a file record, copying a string, creating a process, displaying a window, getting PATH?（題意整理）

## 中文重點與逐步講解
檔案讀取與建立行程通常請求核心服務；視窗顯示通常間接涉及 OS；strcpy/getenv 可在 user mode 完成。system call 可造成 mode switch，不一定 context switch。

## 推導答案
A、C、D（一般服務層級解讀）

## 常見陷阱
緩衝讀取未必每次 syscall；視窗 API 不是單一直接 syscall。

## 單字
|英文|中文|
|---|---|
|system call|系統呼叫|
|kernel|核心|
|user mode|使用者模式|
|mode switch|模式切換|
|context switch|情境切換|

[返回索引](README.md)
