# Q8 銀行家演算法（Bankers-Algorithm）

來源：中興115計組與作業系統甲組教學對話整理；本檔為重編筆記，非逐字原卷或官方詳解。未重新取得原卷的部分，選項與原文需核對。

## 英文題意
Total=(10,5,7); P1 requests (1,0,2). Determine safe sequence.（題意整理）

## 中文重點與逐步講解
|P|Allocation|Max|Need|
|---|---|---|---|
|P0|0,1,0|7,5,3|7,4,3|
|P1|2,0,0|3,2,2|1,2,2|
|P2|3,0,2|9,0,2|6,0,0|
|P3|2,1,1|2,2,2|0,1,1|
|P4|0,0,2|4,3,3|4,3,1|

Need=Max−Allocation；Available=(3,3,2)。暫配後 Work=(2,3,0)，P1 Need=(0,2,0)，Allocation=(3,0,2)。依序 P1,P3,P4,P0,P2，Work 變 (5,3,2),(7,4,3),(7,4,5),(7,5,5),(10,5,7)。

## 推導答案
C：安全序列 P1 P3 P4 P0 P2。

## 常見陷阱
B 若再核准 P0 (0,2,0) 會不安全，但不代表已死結。四必要條件：mutual exclusion、hold and wait、no preemption、circular wait。

## 單字
|英文|中文|
|---|---|
|allocation|已配置資源|
|available|可用資源|
|need|剩餘需求|
|safe sequence|安全序列|
|deadlock|死結|
|unsafe state|不安全狀態|
|mutual exclusion|互斥|
|hold and wait|占有且等待|
|no preemption|不可搶占|
|circular wait|循環等待|

[返回索引](README.md)
