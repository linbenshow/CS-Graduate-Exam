# 中興113｜題意整理 Q1–17

來源：國立中興大學113學年度碩士班招生考試，資訊工程學系甲組，計算機組織與作業系統，第1–7頁（原卷文字已重新查核；Q17 表格亦檢視 PDF 頁面）。非官方答案；以下為整理與推導。

為方便自測，僅重述題意，不列答案。原始英文請對照原卷。

## Q1 Process / Thread / Two-phase locking

判斷同一行程執行緒的空間、兩階段鎖定、程式／行程、PC、Ready 狀態。

## Q2 User vs Kernel Threads

使用者層執行緒相較核心層的優點：context switch、creation、message passing、responsiveness、multiprocessors。

## Q3 CPU Scheduling

四個 burst 4,10,8,2；同時到達，原序 P1–P4，總 turnaround ≤65；比較 FCFS、SJF、RR q=8、q=4、q=∞。

## Q4 fork

初值 value=10；child +15；parent wait 後 +3；求兩行輸出。

## Q5 Page Replacement

比較 FIFO、LRU、OPT：何者可能優於另一個、三者 fault 相同、LRU 增加 frame 後 fault 增加、OPT 能否於真實 OS 一般線上實作。

## Q6 Banker’s Algorithm

Allocation/Max/Available 表及兩個安全序列與 P1=(0,4,2,0)、P2=(1,0,0,0) 請求；找不正確敘述。

## Q7 LRU

三個 frame；參考串 1 2 3 4 2 3 4 1 2 1 1 3 1 4。

## Q8 Semaphore

S=1、M=0；P1 wait(S),print11,signal(S),print12,signal(M)；P2 wait(S),print21,signal(S),wait(M),print22；判斷不可能的輸出。

## Q9 Synchronization

判斷 wait/signal 原子性、死結四條件、單處理器 spinlock、忽略死結及 semaphore/conditional critical region。

## Q10 Deadlock

死結四條件、單／多實例資源配置圖、銀行家演算法 Safe/Unsafe。

## Q11 Inode

8KB block、4B pointer；9 direct、single/double/triple 各一；讀取前5120個資料區塊，包含 primary index。

## Q12 Amdahl’s Law

6 processors、speedup 4，求 sequential percentage。

## Q13 Pipeline

IF/ID/EX/MEM/WB=190/120/150/180/100ps，register=10ps；無 offset，使 ALU 與 MEM 平行，求 speedup。

## Q14 GPU

CPU/GPU 對多層快取、加速器、平行性、頻寬的設計差異。

## Q15 Hardware Multithreading

Fine-grained、Coarse-grained 切換及短長 stall、個別 thread 效能。

## Q16 Cache Miss CPI

5GHz、base CPI=1、miss handling 60ns、每指令 miss rate 2%，總 CPI。

## Q17 RAID 4

New D0=7453，D0=AB9C，D1=AABB，D2=0098，D3=1234，P=2FFE（hex），small write update。
