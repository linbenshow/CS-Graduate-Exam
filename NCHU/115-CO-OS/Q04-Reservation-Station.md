# Q4 保留站與重新命名（Reservation-Station）

來源：中興115計組與作業系統甲組教學對話整理；本檔為重編筆記，非逐字原卷或官方詳解。未重新取得原卷的部分，選項與原文需核對。

## 英文題意
How do reservation stations interact with register renaming to support out-of-order execution?

## 中文重點與逐步講解
RS 保存運算元及生產者標籤，準備好後可發射。RAT 維持邏輯暫存器到實體暫存器的映射；ROB 追蹤依序提交。RAW 真相依；WAR/WAW 名稱相依可透過重新命名消除。

## 推導答案
A（推導）

## 常見陷阱
RS 不取代 ROB；renaming 不消除 RAW。

## 單字
|英文|中文|
|---|---|
|reservation station|保留站|
|operand|運算元|
|register renaming|暫存器重新命名|
|reorder buffer|重排序緩衝器|
|out-of-order execution|亂序執行|
|RAW|寫後讀|
|WAR|讀後寫|
|WAW|寫後寫|

[返回索引](README.md)
