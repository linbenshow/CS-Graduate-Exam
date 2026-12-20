# 中興113｜逐題解析 Q1–19

來源：國立中興大學113學年度碩士班招生考試，資訊工程學系甲組，計算機組織與作業系統，第1–8頁（原卷文字與 Q17–Q19 圖表已查核）。非官方答案；以下為整理與推導。

## Q1 Process / Thread / Two-phase locking

**推導答案：B、E（依標準模型）**

執行緒共享 heap/code/data，但各自 stack、PC、registers，故 A、D 錯。兩階段鎖定先取得鎖而不釋放、後釋放而不再取得（B）。程式是被動實體，執行中的行程是主動實體，故 C 的後半句錯。Ready 尚未執行，不能主動發出阻塞 I/O（E）。

## Q2 User vs Kernel Threads

**推導答案：A、B、C（傳統 many-to-one 教材解讀）**

使用者層建立與切換通常無須核心介入；同一行程內通訊較低成本。阻塞系統呼叫可能阻塞整個 many-to-one 行程，且無法同時利用多核心。現代 M:N 或實作不同可能改變特性。

## Q3 CPU Scheduling

**推導答案：A、B、D、E**

FCFS 完成時間 4,14,22,24，總64；SJF 順序 P4 P1 P3 P2，完成 2,6,14,24，總46。RR8 完成順序 P1 P3 P4 P2，時間4,20,22,24，總70；RR4 完成 P1 P4 P3 P2，時間4,14,22,24，總64；∞ 等同 FCFS。Turnaround=completion−arrival；waiting=turnaround−burst。

## Q4 fork

**推導答案：A、D：25、13**

fork 成功後父子有獨立位址空間（可用 COW 實作）；子行程改變 value 不影響父行程；wait 只等待終止，不合併記憶體。

## Q5 Page Replacement

**推導答案：A、B、C（一般線上模型）**

FIFO 與 LRU 可能各自勝過對方；若工作集小或參考序列適合也可三者相同。LRU 是 stack algorithm，不會發生 Belady anomaly；OPT 需要知道未來參考，一般線上 OS 無法精確實作，已知序列的離線模擬則可以。

## Q6 Banker’s Algorithm

**推導答案：D**

Available=(1,5,2,0)，Need 依 P0–P4 為 0000、0750、1002、0020、0642。安全序列 P0 P2 P1 P3 P4 與 P0 P2 P4 P3 P1 均可。P1 請求後 Work=(1,1,0,0)，P0、P2、P1 等可完成。P2 請求後 Work=(0,5,2,0)，P0 完成後 (0,5,3,2)，P2 可完成並釋放 (2,3,5,4)，故可核准。Request≤Need、≤Available 後仍須安全檢查。

## Q7 LRU

**推導答案：C：8 faults**

F F F F H H H F F H H F H F，共8 fault、6 hit。每次 hit 也要更新最近使用順序。

## Q8 Semaphore

**推導答案：D**

11 必須先於12；21 必須先於22；22 一定晚於12，因 P2 wait(M) 需等 P1 signal(M)。因此 11→21→22→12 不可能。

## Q9 Synchronization

**推導答案：E（傳統教材）**

wait/signal 需原子執行；四條件同時滿足可能死結；單處理器自旋通常不合適；一般 OS 對通用死結常採忽略策略。Semaphore 與 conditional critical region 可互相表達同步功能（E 說不等價）。

## Q10 Deadlock

**推導答案：C**

死結必須滿足互斥、持有並等待、不可搶占、循環等待。每類資源只有一實例且有環即死結；多實例有環未必死結。Safe 有安全序列；Unsafe 不保證完成，但不等於已死結。Prevention 破壞必要條件；Avoidance 做安全性檢查；Detection/Recovery 找出並解除既有死結。原卷題幹有重複的 C 類敘述，仍按選項作答。

## Q11 Inode

**推導答案：E：5125（索引讀後可重用）**

K=8192/4=2048；direct 9，single 2048，double 剩3063。Double 下層 ceil(3063/2048)=2，另上層1；single1、primary1，共5個索引，資料5120+5=5125。層數不等於區塊數。

## Q12 Amdahl’s Law

**推導答案：A：10%**

S=1/[s+(1−s)/N]。1/4=(5s+1)/6，s=0.1，parallel=90%。理想最大加速比=1/s；忽略額外平行成本。

## Q13 Pipeline

**推導答案：B：2.95（改造後基準）；C：3.70（改造前基準）**

合併 EX/MEM=max(150,180)=180。改造後 single-cycle=590ps；clock=max(190,120,180,100)+10=200ps；穩態 590/200=2.95。原始 single-cycle 740/200=3.70 包含改造效果；題意未完全指定比較基準。Latency 與 Throughput 不同；理想 k 階段 n 指令需 n+k−1 cycles，加入 stalls。傳統五階段完整 forwarding 下，ALU→相依 ALU 0 stall；立即 load-use 1 stall；load 的結果 MEM 才產生。WB 寫回、ID 讀取。

## Q14 GPU

**推導答案：A（傳統教材比較）**

GPU 典型依賴大量並行執行緒隱藏記憶體延遲，追求吞吐量、頻寬；CPU 傾向低延遲。現代 GPU 亦使用多層快取，不能說 GPU 無 Cache。Latency=單次時間；Throughput=每秒工作量；Bandwidth=每秒傳輸資料量。SIMT=Single Instruction Multiple Threads。

## Q15 Hardware Multithreading

**推導答案：D**

Fine 每週期選擇就緒 thread，可隱藏短長停滯但個別 thread 可能變慢；Coarse 遇高成本長 stall 才切換，不擅長短 stall；SMT 同一週期可發射多個 thread 指令。實體核心與邏輯處理器不同。

## Q16 Cache Miss CPI

**推導答案：D：7**

週期=1/5=0.2ns；penalty=60×5=300 cycles；CPI=1+0.02×300=7。若 miss rate 是 per access，另乘每指令平均存取次數。執行時間=IC×CPI×Clock Period。

## Q17 RAID 4

**推導答案：C：F031（以指定舊 P 更新）**

P′=P⊕D0⊕D0′；2FFE⊕AB9C=8462，⊕7453=F031。原表舊資料 XOR=138B 並非2FFE；完整重算新 parity=CC44，不在選項。原卷頁面已核對，故保留歧義。典型 read-modify-write 讀舊資料＋舊 parity、寫新資料＋新 parity，共4 I/O；需假設舊 parity 正確才能維護一致性。

## Q18 4-bit Adder/Subtractor

**推導答案：B 的四個位元各接一個 XOR，另一輸入均接 sub；A 直入，c0=sub。**

B XOR 0=B，B XOR 1=NOT B。因此 S=A+(B XOR {4{sub}})+sub（取低四位元）。sub=0 為 A+B；sub=1 為 A+NOT B+1=A−B（mod 16）。最後 carry-out 與 signed overflow 不等價。二補數為逐位反相再加1。

```text
b3 ─ XOR ─┐
b2 ─ XOR ─┤
b1 ─ XOR ─┼→ B input of four-bit adder
b0 ─ XOR ─┘
sub feeds each XOR and c0; A input unchanged.
```

## Q19 Pipeline Forwarding

**推導答案：$2 由 MEM/WB → EX；$3 由 EX/MEM → EX。**

lw 寫 $2，add 寫 $3，sub 讀兩者並寫 $4。兩重 RAW 相依。標準五階段、完整 forwarding、無其他停滯時：

|指令|C1|C2|C3|C4|C5|C6|C7|
|---|---|---|---|---|---|---|---|
|lw|IF|ID|EX|MEM|WB|||
|add||IF|ID|EX|MEM|WB||
|sub|||IF|ID|EX|MEM|WB|

C4 結束：lw 的載入值在 MEM/WB、add 的 ALU 結果在 EX/MEM。C5 兩條路徑直接送入 sub 的 EX/ALU 兩個輸入。原卷簡化框圖可以畫成 WB 端→EX（$2）、MEM 端→EX（$3），但精確來源是相應的管線暫存器。標明暫存器號碼。0 stall，共 3+5−1=7 cycles。緊鄰 lw 的消費者一般需 1 stall；中間有一條獨立指令即能隱藏此延遲。Forwarding 不取消 WB。

## 共通解題提醒

- 英文辨識：false / incorrect 是找錯誤選項；only / both / must / may 是範圍關鍵。
- QoS：數值精確與單位一致；CPI 是週期/指令，IPC 是指令/週期。
- 管線合併需依相依性，取最大值而非把同時工作的階段相加；先確定 speedup 基準與指令數。
- 排程、缺頁、銀行家需畫表；不把已講解當作獨立掌握。
