# Q2 單一記憶體埠（Structural-Hazard）

來源：中興115計組與作業系統甲組教學對話整理；本檔為重編筆記，非逐字原卷或官方詳解。未重新取得原卷的部分，選項與原文需核對。

## 英文題意
Five-stage pipeline, N instructions, one memory port shared by IF and MEM; every instruction accesses memory in both stages.（題意整理）

## 中文重點與逐步講解
理想週期 N+4。IF 與 MEM 同時需要埠時必須停一方；若 MEM 優先，IF 發射週期呈 1,2,3,7,8,9,13…，故 T=N+4+3 floor((N−1)/3)。例如 N=2 時 T=6。

## 推導答案
原討論預期 A：2N+3，但非普遍精確公式；依排程假設而異。

## 常見陷阱
2N 是記憶體存取次數，不是直接等於總週期。畫時序圖驗證。

## 單字
|英文|中文|
|---|---|
|structural hazard|結構冒險|
|memory port|記憶體埠|
|stall|停滯|
|instruction fetch|指令擷取|

[返回索引](README.md)
