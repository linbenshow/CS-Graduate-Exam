# Q12 虛擬化（Virtualization）

來源：中興115計組與作業系統甲組教學對話整理；本檔為重編筆記，非逐字原卷或官方詳解。未重新取得原卷的部分，選項與原文需核對。

## 英文題意
Which statements about VM, JVM, VFS, containers and hypervisors are correct?（題意整理）

## 中文重點與逐步講解
Java source→javac→bytecode→JVM interpreter/JIT→native execution。VFS 提供統一檔案系統介面。VM 有獨立 guest kernel，container 通常共享底層 kernel。Type1 直接運作於硬體，Type2 位於 host OS 上。

## 推導答案
C 最明確；A 在傳統 VM 抽象描述下有解釋空間。

## 常見陷阱
JVM 不把 native code 翻譯成 bytecode；container 不包含完整 guest kernel；I/O 效能取決於實作。

## 單字
|英文|中文|
|---|---|
|virtual machine|虛擬機器|
|JVM|Java虛擬機器|
|VFS|虛擬檔案系統|
|container|容器|
|hypervisor|虛擬機器監控器|
|bare-metal|裸機型|
|hosted|寄宿型|
|bytecode|位元組碼|

[返回索引](README.md)
