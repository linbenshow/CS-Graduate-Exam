# 考前複習

## 公式

|考點|公式與條件|
|---|---|
|CPU time|IC×CPI×cycle time|
|IPC/CPI|IC/cycles；cycles/IC|
|Pipeline|N+k−1（理想單發射）|
|Superscalar|ceil(IC/W)+額外不重疊 stalls|
|AMAT|HT1+MR1(HT2+MR2×MP2)|
|Banker|Need=Max−Allocation；Work+=Allocation|
|RR|WT=CT−AT−CPU−I/O|
|Paging|Pages=VA space/page size；Frames=RAM/page size|
|Offset|log2(page size in bytes)|
|TLB|T+M+(1−H)LM（循序、無缺頁）|
|Page fault|EAT=(1−p)M+pF|
|單位|KB=2^10B，MB=2^20B，GB=2^30B；ms=10^6ns|

## 逐題陷阱
- [Q1](Q01-Pipeline-Depth.md): Cycle time 是時間，cycle count 是週期數；latency 與 throughput 不同。
- [Q2](Q02-Structural-Hazard.md): 2N 是記憶體存取次數，不是直接等於總週期。畫時序圖驗證。
- [Q3](Q03-IPC.md): 管線變深通常改善時脈頻率，不保證 IPC；不可把兩者混為一談。
- [Q4](Q04-Reservation-Station.md): RS 不取代 ROB；renaming 不消除 RAW。
- [Q5](Q05-Cache-AMAT.md): L2 命中率為條件機率，兩層皆 miss 機率 0.5%。
- [Q6](Q06-MESI.md): 同調不等於 RAM 永遠最新；需由協定供應最新資料。
- [Q7](Q07-System-Call.md): 緩衝讀取未必每次 syscall；視窗 API 不是單一直接 syscall。
- [Q8](Q08-Bankers-Algorithm.md): B 若再核准 P0 (0,2,0) 會不安全，但不代表已死結。四必要條件：mutual exclusion、hold and wait、no preemption、circular wait。
- [Q9](Q09-Page-Replacement.md): FIFO 可能有 Belady anomaly，LRU/OPT 不會；LRU 並非每次都優於 FIFO。
- [Q10](Q10-Page-Table.md): Offset 不變；libc 不是頁表管理者。32-bit、4KiB、4-byte PTE 的平面頁表大小 4MiB。
- [Q11](Q11-Virtual-Memory.md): Valid bit 不等於 Dirty bit；TLB miss 不一定是 page fault。
- [Q12](Q12-Virtualization.md): JVM 不把 native code 翻譯成 bytecode；container 不包含完整 guest kernel；I/O 效能取決於實作。
- [Q13](Q13-Fork-Exec.md): 原卷 execlp 呼叫路徑/參數有疑義；正確示例 execlp("/bin/ls", "ls", (char *)NULL)。全域變數並非跨行程共享；不能直接套 2^n。
- [Q14](Q14-Round-Robin.md): Waiting time 不含 I/O；response time=第一次執行−arrival。Quantum 太大趨近 FCFS，太小增加切換成本。
- [Q15](Q15-Paging-Address.md): 位元數與數量不同。byte-addressable 每位址對應1 byte；二進位容量慣例。
- [Q16](Q16-TLB.md): less than 不包含等於；若只允許整數百分比最低81%；假設循序查詢且無缺頁。
- [Q17](Q17-Page-Fault.md): 1ms=10^6ns；缺頁雖少但成本巨大。Demand paging 按需載入；thrashing 為頻繁置換使有效工作下降。
- [Q18](Q18-Cache-Write-Policy.md): WT+WA 同樣傳遞寫入；多核心同調另需 MESI 等協定。Hit 決定何時傳遞，Miss 決定是否配置。
- [Q19](Q19-Superscalar-IPC.md): 原題未指定實際排程、重疊與非獨立指令發射限制，真實 IPC 不唯一。若另規定只能單發射則需另算。

## 複習方式
英文讀題→整理條件→獨立推導→批改→變化題重測。已講解不代表已掌握。
