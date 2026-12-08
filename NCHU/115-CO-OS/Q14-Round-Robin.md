# Q14 循環排程（Round-Robin）

來源：中興115計組與作業系統甲組教學對話整理；本檔為重編筆記，非逐字原卷或官方詳解。未重新取得原卷的部分，選項與原文需核對。

## 英文題意
Quantum=5; P1 arrival0 CPU9; P2 arrival3 CPU4 I/O5 CPU3; P3 arrival6 CPU5. Sum of waiting time?

## 中文重點與逐步講解
CPU: 0–5 P1 | 5–9 P2 | 9–13 P1 | 13–18 P3 | 18–21 P2。P2 I/O 9–14。CT=(13,21,18)。WT=CT−AT−CPU−I/O，得到 (4,6,7)。

## 推導答案
B：17

## 常見陷阱
Waiting time 不含 I/O；response time=第一次執行−arrival。Quantum 太大趨近 FCFS，太小增加切換成本。

## 單字
|英文|中文|
|---|---|
|round robin|循環排程|
|time quantum|時間片|
|arrival time|到達時間|
|CPU burst|CPU執行區段|
|waiting time|等待時間|
|turnaround time|周轉時間|
|response time|回應時間|
|preemption|搶占|

[返回索引](README.md)
