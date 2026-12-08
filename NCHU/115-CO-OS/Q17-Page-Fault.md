# Q17 缺頁率與 EAT（Page-Fault）

來源：中興115計組與作業系統甲組教學對話整理；本檔為重編筆記，非逐字原卷或官方詳解。未重新取得原卷的部分，選項與原文需核對。

## 英文題意
Normal EAT 80 ns, page fault service 10 ms, fault rate 0.004; round to one decimal place.

## 中文重點與逐步講解
10ms=10^7ns；p=0.004=0.4%。EAT=(1−p)M+pF=0.996×80+0.004×10^7=40079.68 ns→40079.7 ns。反推上限 p≤(target−M)/(F−M)。

## 推導答案
B：40079.7 ns

## 常見陷阱
1ms=10^6ns；缺頁雖少但成本巨大。Demand paging 按需載入；thrashing 為頻繁置換使有效工作下降。

## 單字
|英文|中文|
|---|---|
|demand paging|需求分頁|
|page fault|缺頁|
|service time|服務時間|
|nanosecond|奈秒|
|millisecond|毫秒|
|decimal place|小數位數|
|thrashing|顛簸現象|
|working set|工作集合|

[返回索引](README.md)
