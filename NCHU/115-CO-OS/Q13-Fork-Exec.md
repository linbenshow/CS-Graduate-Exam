# Q13 行程建立（Fork-Exec）

來源：中興115計組與作業系統甲組教學對話整理；本檔為重編筆記，非逐字原卷或官方詳解。未重新取得原卷的部分，選項與原文需核對。

## 英文題意
Initial value=2; do { pid=fork(); if(pid==0) value--; else {fork(); execlp(...);} } while(value>=0); count processes including initial parent.（程式題意整理）

## 中文重點與逐步講解
fork 成功父回傳 child PID，子回傳0；exec 成功取代映像不新增行程。每輪只有第一個子行程繼續，父與第二子 exec。value=2,1,0 共三輪，1+2×3=7。

```text
P0
├─P2 (exec)
└─P1
  ├─P4 (exec)
  └─P3
    ├─P6 (exec)
    └─P5 (value=-1)
```

## 推導答案
E：7（假設 fork/exec 成功）

## 常見陷阱
原卷 execlp 呼叫路徑/參數有疑義；正確示例 execlp("/bin/ls", "ls", (char *)NULL)。全域變數並非跨行程共享；不能直接套 2^n。

## 單字
|英文|中文|
|---|---|
|fork|建立子行程|
|exec|替換程式映像|
|parent process|父行程|
|child process|子行程|
|process tree|行程樹|

[返回索引](README.md)
