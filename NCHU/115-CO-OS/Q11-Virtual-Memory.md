# Q11 虛擬記憶體、COW（Virtual-Memory）

來源：中興115計組與作業系統甲組教學對話整理；本檔為重編筆記，非逐字原卷或官方詳解。未重新取得原卷的部分，選項與原文需核對。

## 英文題意
Choose correct statements about valid/invalid bit, copy-on-write, TLB, isolation.（題意整理）

## 中文重點與逐步講解
Dirty bit 表示尚待保存的修改；valid/present 表示映射有效或駐留（依架構）。COW：fork 後父子先共享頁框，寫入時才分離；TLB 快取轉譯資訊；VM 支援隔離與保護。

## 推導答案
C、D、E（推導）

## 常見陷阱
Valid bit 不等於 Dirty bit；TLB miss 不一定是 page fault。

## 單字
|英文|中文|
|---|---|
|copy-on-write|寫入時複製|
|dirty bit|修改位元|
|valid bit|有效位元|
|isolation|隔離|
|protection|保護|
|TLB|轉譯後備緩衝器|

[返回索引](README.md)
