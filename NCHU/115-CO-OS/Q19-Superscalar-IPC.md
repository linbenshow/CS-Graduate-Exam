# Q19 四發射超純量 IPC（Superscalar-IPC）

來源：中興115計組與作業系統甲組教學對話整理；本檔為重編筆記，非逐字原卷或官方詳解。未重新取得原卷的部分，選項與原文需核對。

## 英文題意
4-issue CPU, 300 instructions: 30% dependent (1-cycle stall each), 10% load (2), 20% branch (3), remaining independent. Compute average IPC.（題意整理）

## 中文重點與逐步講解
理想週期 300/4=75。額外停滯 90×1+30×2+60×3=330。總405，IPC=300/405=20/27≈0.741，CPI=1.35。

### 追問：為什麼獨立指令不用乘 0.4？
基本成本已包含所有300指令，獨立120個的分攤基準成本為120/4=30，額外停滯為120×0=0。拆開基本成本 22.5+7.5+15+30=75。不能再加一次30。

## 推導答案
約0.741（假設停滯不重疊且基準四發射）

## 常見陷阱
原題未指定實際排程、重疊與非獨立指令發射限制，真實 IPC 不唯一。若另規定只能單發射則需另算。

## 單字
|英文|中文|
|---|---|
|superscalar|超純量|
|issue width|發射寬度|
|dependent|相依的|
|independent|獨立的|
|remaining|剩餘的|
|each|每一個|
|penalty|額外代價|
|instruction-level parallelism|指令層級平行性|
|bottleneck|瓶頸|

[返回索引](README.md)
