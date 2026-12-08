# Q5 雙層快取平均存取時間（Cache-AMAT）

來源：中興115計組與作業系統甲組教學對話整理；本檔為重編筆記，非逐字原卷或官方詳解。未重新取得原卷的部分，選項與原文需核對。

## 英文題意
L1 hit time 1 cycle, hit rate 90%; L2 hit time 5 cycles, hit rate 95%; L2 miss penalty 50 cycles. Find AMAT.

## 中文重點與逐步講解
AMAT=HT1+MR1(HT2+MR2×MP2)=1+0.1(5+0.05×50)=1.75。1000 次存取：900 次成本1、95 次成本6、5 次成本56；加權平均相同。

## 推導答案
C：1.75 cycles

## 常見陷阱
L2 命中率為條件機率，兩層皆 miss 機率 0.5%。

## 單字
|英文|中文|
|---|---|
|cache|快取|
|hit rate|命中率|
|miss penalty|未命中代價|
|AMAT|平均記憶體存取時間|
|temporal locality|時間區域性|
|spatial locality|空間區域性|

[返回索引](README.md)
