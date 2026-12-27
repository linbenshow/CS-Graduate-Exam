# 易混淆詞與同類用法

[分類單字庫](VOCABULARY_BY_TOPIC.md) · [頻率與分卷來源](VOCABULARY.md)

先讀最左欄的英文，自己判斷差異，再看右欄。表內有補充說法與自編例子，只用來比較，詞頻仍依原始資料計算。

## 讀題先找限制

|一起看|如何分辨|看到就先寫|
|---|---|---|
|at least / no less than / more than|前兩個包含下限，最後一個排除下限|at least 5 是 ≥ 5，more than 5 是 > 5|
|at most / no more than / does not exceed / less than|前三個包含上限，最後一個排除上限|at most 8 是 ≤ 8，less than 8 是 < 8|
|exactly / at least one / each|恰好、至少一個、每一個|先寫 = k、≥ 1 或「對每個」|
|decrease by / decrease to|減少量與終值|從 10 開始，by 3 得 7，to 3 得 3|
|assume / assuming / suppose / given|都可引入前提，given 後面也常接名詞|把條件圈起來，再找主句|
|subject to / such that / satisfy|受限於、使得、滿足|抽出限制式，分開列所求|
|necessary / sufficient / if and only if|必要、充分、充要|若 A 是 B 的必要條件，寫 B ⇒ A|
|except / incorrect / none of the above|排除例外、找錯、以上皆非|先在題號旁寫「找對」或「找錯」|
|the former / the latter / respectively|前者、後者、分別依序|A、B 對應 3、5 時，A 配 3|
|find / determine / prove / verify|求出、判定、證明、核對|決定交數值、真假、推導或驗算|
|minimum / minimize / optimum|最小值、使最小、最佳值|先確認目標是成本最低或效能最高|
|cause / caused by / result|原因和結果的方向|A is caused by B 寫 B → A|

## 同一系統的不同角色

|一起看|如何分辨|第一步|
|---|---|---|
|program / process / thread|程式、執行中的行程、執行緒|先分共用資源與各自的 PC、stack|
|user thread / kernel thread / core|使用者層、核心層、硬體核心|先畫映射，並行上限受可排程的核心執行緒和硬體限制|
|mode switch / context switch / system call|權限改變、切換執行上下文、請求核心服務|進核心後仍可能執行同一行程|
|waiting time / response time / turnaround time|等 CPU 的累計時間、首次回應時間、周轉時間|先標 arrival、第一次執行和完成時刻|
|synchronization / mutual exclusion / semaphore|同步目標、互斥限制、實作工具|看要排先後，還是禁止同時進入|
|safe sequence / unsafe state / deadlock|能保證完成、無安全保證、已互等卡死|檢查能否依序釋放資源，勿把不安全判成必然死結|
|page / frame / offset|虛擬頁、實體頁框、頁內位移|頁大小先決定位移位元|
|TLB miss / page fault / cache miss|沒有快取的轉譯、頁面存取例外、快取未命中|先判斷缺的是轉譯、頁面還是資料區塊|
|FIFO / LRU / LFU / OPT|最早進入、最久沒用、最少次、下次最晚用|同一存取序列分別記時間、次數或未來位置|
|valid bit / dirty bit|內容是否有效、資料是否已修改|有效且已修改的回寫式快取區塊遭替換才需回寫|
|write through / write back|寫入下層的時機|先看寫入命中時怎麼做|
|write allocate / no write allocate|寫入未命中時是否把區塊帶入快取|這和寫回時機是兩個選擇|
|hit rate / miss rate / miss penalty|命中比例、未命中比例、一次未命中的額外代價|前兩項同分母才互補，最後一項有時間或週期單位|
|per instruction / per access|每條指令、每次存取|只有每次存取的未命中率才要再換算每指令存取次數|
|bandwidth / throughput / latency|傳輸能力、每秒完成量、單次等待時間|先看單位是 bytes/s、工作量/s 或秒|
|CPI / IPC / clock rate|週期除以指令、指令除以週期、每秒週期|同一執行區間的 CPI 和 IPC 互為倒數|
|forwarding / bypassing / stall|前兩個在管線題皆指資料轉送，第三個是停頓|先查產生時間是否早於需求時間|
|RAW / WAR / WAW|後讀依賴先寫、後寫不可超越先讀、兩次寫入須保持正確次序|按先後指令列讀寫集合，再查相同暫存器|
|capacity / conflict / compulsory miss|容量不足、位置衝突、首次存取|先看是否首次，再用同容量全相聯模型比較|

## 資料結構、演算法與數學

|一起看|如何分辨|第一步|
|---|---|---|
|complete / full / balanced|層序靠左填滿、每個內節點孩子數固定、高度受限|看缺口、孩子數及平衡條件|
|depth / height / level|由根往下、由該點往最深葉、所在層|確認從 0 或 1 起算，以及算邊或節點|
|preorder / inorder / postorder / level-order|根先、根中、根後、逐層|先標根在哪個時間點輸出|
|heap / binary search tree|父子間的堆序、左右子樹的鍵值規則|BST 的中序走訪依鍵值排序，堆積無此保證|
|insert / insertion / inserting|動詞、名詞、動名詞或分詞|看 after inserting 是在插入後做判斷|
|delete / remove / delete-min|刪除、移除、刪除最小值|先標被刪對象，堆積再恢復堆序|
|subsequence / substring / subarray|子序列可跳，子字串、子陣列通常連續|先圈出 contiguous|
|collision / chaining / open addressing|碰撞事件、鏈結法、開放定址法|確定衝突時是接串列或繼續探測|
|BFS / DFS / topological sorting|逐層、先深入、先後相依|分清佇列、回溯及入度歸零|
|shortest path / minimum spanning tree|指定點間距離、全圖連通總邊權|最短路徑樹的總邊權未必最小|
|negative edge / negative cycle|單邊為負、整個環的權重和為負|再查起點能否到達，負邊不必然成環|
|worst-case / average / amortized|單次最壞、指定分布下平均、一串操作的成本分攤|攤銷分析不靠輸入機率|
|rank / nullity / dimension|像空間維度、核空間維度、一般空間維度|矩陣有 n 欄時 rank + nullity = n|
|eigenvalue / eigenvector / eigenspace|倍率、非零方向、含零向量的整個解空間|先求 λ，再解 (A − λI)v = 0|
|necessary / sufficient for diagonalization|相異特徵值足以對角化，重根仍可能可對角化|檢查是否有足夠獨立特徵向量|
|cycle / kernel / degree / order|圖、處理器、矩陣與多項式中語義會變|看鄰近名詞，cycle 可指環或時脈週期，kernel 可指作業系統核心或零空間|
