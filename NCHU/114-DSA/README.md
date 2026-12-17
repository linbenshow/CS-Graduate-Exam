# 中興大學 114 資料結構與演算法（甲組）

[原始試卷](https://drive.google.com/file/d/1v6m2k0BFkqC3IupBAzaRjjK3Yq5hrhh4/view)。以下為自行推導的教學筆記，非官方解答。Q1–Q2 位於試卷第1頁（PDF第2頁）。

## Q1 比較式與非比較式排序
答案 C：Counting Sort。Heap、Quick、Merge 均為比較式排序；Counting 以整數鍵值頻率排序。比較模型最壞情況下界 Ω(n log n)。

|排序|最佳|平均|最壞|穩定|原地|
|---|---|---|---|---|---|
|Bubble（提前終止）|n|n²|n²|是|是|
|Insertion|n|n²|n²|是|是|
|Selection|n²|n²|n²|否|是|
|Heap|n log n|n log n|n log n|否|是|
|Quick|n log n|n log n|n²|否|是（不計堆疊）|
|Merge（陣列）|n log n|n log n|n log n|是|否|
|Counting（標準穩定版）|n+k|n+k|n+k|是|否|
|LSD Radix（穩定子排序）|d(n+k)|d(n+k)|d(n+k)|是|否|

時間欄為常見 Big-O 上界，k 為鍵值範圍或基數，d 為位數。穩定性指相同鍵值的相對順序不變。Bubble 僅嚴格大於才交換；Selection 與 Heap 跨位置交換可反轉相同鍵值，例如 [3A,3B,1] → [1,3B,3A]。Heap 可直接在原始陣列以迭代 Heapify 使用 O(1) 額外空間；零起始索引左右子節點 2i+1、2i+2，父節點 floor((i−1)/2)（非根）。

## Q2 最差時間複雜度
答案 B：Merge Sort。最差 O(n log n)，因為約 log₂n 層、每層合併 O(n)。Bubble、Insertion、Selection 的最差時間皆 O(n²)。Best worst-case 是比較各演算法最壞情況，而非比較最佳情況。

單字：comparison-based 比較式、non-comparison-based 非比較式、stable 穩定、in-place 原地、auxiliary space 輔助空間、relative order 相對順序、worst-case 最差情況、best-case 最佳情況、frequency 頻率、lower bound 下界、time complexity 時間複雜度。

## Q3 演算法設計策略
預期答案 D：Dynamic Programming。原題只描述有限資源與限制下的最大價值，未明定問題結構，故不能普遍保證 DP 最有效率。以 0/1 背包為理解範例；分數背包則可採單位價值貪婪法。

- Greedy 每步取局部最佳；DP 保存子問題最佳結果。0/1 背包反例：容量6，物品（重量,價值）=(4,9),(3,6),(3,6)，比例貪婪得9，最佳值12。
- 定義 dp[i][w] 為前 i 件物品在容量 w 下最大價值。若 w≥wi，dp[i][w]=max(dp[i−1][w],dp[i−1][w−wi]+vi)，否則沿用上一列。初始列為0（重量為正整數）。
- 練習：容量5，物品(2,3),(3,4),(4,6)，容量0～5的三列為 [0,0,3,3,3,3]、[0,0,3,4,4,7]、[0,0,3,4,6,7]；最佳取前兩件，價值7。
- 時間 O(nW)，二維空間 O(nW)，一維空間 O(W)，陣列長度 W+1。此時間對二進位容量輸入為偽多項式時間。
- 一維轉移 dp[w]=max(dp[w],dp[w−wi]+vi)。0/1 背包容量由大到小，完全背包由小到大（外層迴圈為物品、重量為正整數）。

單字：achievable 可達成的、resources 資源、constraints 限制條件、greedy approach 貪婪法、dynamic programming 動態規劃、optimal substructure 最佳子結構、overlapping subproblems 重疊子問題、state transition 狀態轉移、capacity 容量、pseudo-polynomial 偽多項式、unbounded knapsack 完全背包、fractional knapsack 分數背包。

## Q4 圖論：最短路徑與最小生成樹
答案 A：Bellman-Ford，適用單源最短路徑且允許負邊。若起點可達負環，受其影響的頂點無有限最短距離。

|演算法|核心操作|時間（常見實作）|
|---|---|---|
|Dijkstra|選未確定頂點中累積距離最小者，鬆弛鄰邊；要求非負邊|O((V+E) log V)，binary heap|
|Bellman-Ford|反覆掃描全部邊並鬆弛，最多 V−1 輪；額外一輪檢查可達負環|O(VE)|
|Prim|從任意頂點開始，選樹內外最小跨界邊|O(E log V)，連通圖與 binary heap|
|Kruskal|全圖邊排序，依序選不形成環的邊，常搭配 Union-Find|O(E log E)|

MST 標準問題為連通無向加權圖，允許負邊。鬆弛 d[v]=min(d[v],d[u]+w(u,v))，只從可達頂點更新。
- Dijkstra 練習：無向邊 AB=7, AC=3, BC=2, BD=4, CD=9，從 A 出發，順序 A,C,B,D，最終距離 (0,5,3,9)。
- 同圖 Prim 從 A 選 AC,CB,BD；Kruskal 選 BC,AC,BD；MST 權重9。Prim 不能先選兩端都在樹外的 BC。
- Bellman-Ford 練習：固定順序 A→C(2), B→A(−5), B→C(6), S→A(4), S→B(7)，立即使用新值。以 (S,A,B,C) 排列，三輪為 (0,4,7,∞)、(0,2,7,6)、(0,2,7,4)，第4輪無更新，無可達負環。圖本身無有向環。

單字：weighted directed graph 加權有向圖、negative edge weight 負邊權重、single source 單一起點、vertices 頂點、shortest path 最短路徑、relaxation 鬆弛、negative weight cycle 負權重環、minimum spanning tree 最小生成樹、crossing edge 跨界邊、cumulative distance 累積距離、acyclic 無環、union-find 互斥集合、priority queue 優先佇列。

## Q5 計算複雜度：P、NP、NP-Hard、NP-Complete

- P：確定性多項式時間可判定的語言。NP：Yes 實例具有多項式長度且可在多項式時間驗證的證明；NP 是 Nondeterministic Polynomial Time，而非 Non-Polynomial Time。
- P ⊆ NP；NP-Complete = NP ∩ NP-Hard。NP-Hard 不必屬於 NP，也不必可判定。停機問題不可判定，故不屬於 NP，不是 NP-Complete；在標準多項式時間多對一歸約下為 NP-Hard。
- A ≤p B 表示能以多項式時間轉換 A 的實例為 B 的實例，保留 Yes/No。B∈P ⇒ A∈P；B∈NP ⇒ A∈NP；A 為 NP-Hard ⇒ B 為 NP-Hard。
- 證明新決策問題 X 為 NP-Complete：先證明 X∈NP，再從已知 NP-Complete 問題 Y 建立 Y ≤p X；不能反向歸約取代此步。
- 任一 NP-Complete 問題屬於 P 即推出 P=NP。即使 P=NP，也不代表所有 NP-Hard 問題都可判定，停機問題仍不可判定。P 是否等於 NP 尚未解決。
- TSP 決策版（是否存在總權重不超過 K 的巡迴路線）為 NP-Complete；一般最佳化版為 NP-Hard。SAT、3-SAT 為 NP-Complete。複雜度分類採標準決策問題與多項式時間多對一歸約；最佳化問題使用廣義的 NP-Hard 用法。

單字：statement 敘述、polynomial time 多項式時間、deterministic 確定性的、nondeterministic 非確定性的、decision problem 決策問題、certificate 解答證明、verification 驗證、reduction 歸約、decidable 可判定、undecidable 不可判定、halting problem 停機問題、necessary condition 必要條件、sufficient condition 充分條件、at least as hard as 至少與……一樣困難。

## Q6 字串匹配（String Matching）
- Naive：逐一檢查對齊位置，最壞 O((n−m+1)m)，常簡寫 O(nm)。
- KMP：LPS[i] 是 P[0..i] 的最長相同真前綴與後綴長度，允許重疊。預處理 O(m)，搜尋 O(n)。ABABCABAB 的 LPS 為 [0,0,1,2,0,1,2,3,4]。
- KMP 匹配時 i、j 同時加1；不匹配且 j>0 時 j=lps[j−1]，i 不變；j=0 時 i 加1。回退的右移量為舊 j−新 j，對齊起點 i−j。注意 LPS 的索引來自 Pattern 指標 j，不是 Text 指標 i。例：ABABABAC 的 LPS=[0,0,1,2,3,4,5,0]，i=16、j=7 不匹配，查 LPS[6]=5，i 不變，右移2。
- Boyer-Moore：模式內由右至左比對，Bad Character 與 Good Suffix 規則跳躍，最壞時間依版本而異，基本實作可能 O(nm)。
- Rabin-Karp：Rolling Hash。未取模公式 Hnew=(Hold−a*b^(m−1))*b+c，其中 a 為移除字元編碼，b 為基底，c 為新字元編碼。實際使用取模並正規化負餘數。固定字長算術下單次更新 O(1)。Hash 不同直接排除；相同仍需逐字確認以避免碰撞。良好雜湊條件下尋找第一個匹配期望 O(n+m)，最壞 O(nm)。
- 例：a=1 至 f=6、基底10，badcfe 的長度3視窗雜湊依序 214,143,436,365。dcf 首次匹配索引2。碰撞例：123 mod 13=136 mod 13=6，abc 與 acf 不同。
- n≥m≥1 時搜尋視窗數 n−m+1，若每個視窗比對 m 個字元則總次數 (n−m+1)m；n<m 時沒有完整視窗。例 n=50,m=4，共47個視窗，最壞188次字元比對。

單字：text 原始字串、pattern 搜尋模式、index 索引、first match 第一次匹配、hashing 雜湊、rolling hash 滾動雜湊、hash collision 雜湊碰撞、proper prefix 真前綴、suffix 後綴、substring 子字串、alignment 對齊、mismatch 不匹配、preprocessing 預處理、failure function 失敗函數、overlap 重疊、bad character 壞字元、good suffix 好後綴、search window 搜尋視窗、modulo 取模。

## Q7 Merge Sort 合併排序
- 標準陣列版 Merge Sort 採 Divide and Conquer，遞迴分割至單元素，再合併已排序子陣列；T(n)=2T(n/2)+Θ(n)，最佳、平均、最壞 Θ(n log n)，額外空間 O(n)，穩定（相等時優先取左側），非原地排序。
- Merge 操作比較左右目前首元素，取較小者，僅移動該側指標；一側用完後直接加入另一側剩餘元素，不計元素間比較。
- 教學例：[38,27,43,3,9,82,10] 分成兩側並排序為 [27,38,43] 和 [3,9,10,82] 後，仍須最後一次合併，得到 [3,9,10,27,38,43,82]。
- 兩個非空已排序陣列長度 m,n：元素總數 m+n，最少比較 min(m,n)，最多 m+n−1；標準合併時間 Θ(m+n)。例：左 [2,7,9]、右 [1,5,6]，比較4次，右先用完，結果 [1,2,5,6,7,9]。長度5與8的陣列最少5次、最多12次比較。
- 單字：ascending order 遞增排序、descending order 遞減排序、merge 合併、divide and conquer 分治法、comparison 比較、minimum 最小值、maximum 最大值、auxiliary space 額外空間、stable 穩定、in-place 原地。

## Q8 0/1 Knapsack 背包問題
- DP[i][w]：只考慮前 i 件物品、容量 w 的最大價值。若 w<wi，DP[i][w]=DP[i−1][w]；否則取 max(DP[i−1][w], DP[i−1][w−wi]+vi)。正重量物品的初始列與容量0欄皆為0。
- 口訣：減重量、查上一列、加價值、取最大。不要直接把目前物品價值加到同容量的上一列。
- 教學例：容量9，A(重5,值10)、B(2,4)、C(1,3)、D(3,7)、E(4,6)。依0/1解讀，最佳組合 A,C,D，總重9、總值20。選E的最大價值17，不選E為20。
- 容量0至9的各列：
  - A: 0,0,0,0,0,10,10,10,10,10
  - B: 0,0,4,4,4,10,10,14,14,14
  - C: 0,3,4,7,7,10,13,14,17,17
  - D: 0,3,4,7,10,11,14,14,17,20
  - E: 0,3,4,7,10,11,14,14,17,20
- 時間 O(nW) 為偽多項式，二維空間 O(nW)，一維 O(W)。一維0/1背包容量倒序更新以免重複使用物品；完全背包正序更新（物品外層）。
- 單字：knapsack 背包、capacity 容量、weight 重量、value 價值、corresponding 對應的、exceed 超過、does not exceed 不超過（≤）、such that 使得、maximum total value 最大總價值、remaining capacity 剩餘容量、pseudo-polynomial 偽多項式。

## Q9 DFS Cycle Detection 環路偵測
- 有向圖：White=未拜訪，Gray=探索中（仍在遞迴堆疊），Black=探索完成。遇到 White 遞迴深入；遇到 Gray 發現回邊及環路；遇到 Black 不需再次深入。完整 DFS 需從每個未拜訪頂點啟動。
- 已拜訪不等於仍在堆疊。例 A→B→D、A→C→D 無環路；若先探索 B 分支，C→D 指向已完成的 D。A→B→C→A 則有回邊 C→A。
- 有向圖存在環路若且唯若完整 DFS 有 back edge（指向祖先或自己）。Tree edge 指向未拜訪頂點，forward edge 為非樹邊且指向後代，cross edge 連接無祖先後代關係的頂點。
- 簡單無向圖：遇到已拜訪且不是目前頂點父節點的鄰居可判定環路；不能將返回父節點的同一條無向邊當作環路。
- 鄰接串列實作時間 O(V+E)，額外空間 O(V)（不含圖本身）。負權邊不是一般環路判斷條件；SCC 數量本身也不足以判定。
- 單字：depth-first search 深度優先搜尋、cycle 環路、detect 偵測、vertex/vertices 頂點、traversal 走訪、ancestor 祖先、recursion stack 遞迴堆疊、back edge 回邊、visited 已拜訪、finished 已完成、directed graph 有向圖、undirected graph 無向圖、strongly connected component 強連通分量。

## Q10 Topological Sorting 拓撲排序
- 有向圖存在拓撲排序若且唯若為 DAG；對每條邊 u→v，u 必須在 v 前面。合法順序可以不唯一。具有至少兩個頂點的強連通有向圖必有環路。
- Kahn：計算入度，反覆取出入度0頂點並刪除出邊、更新入度。若處理頂點數少於 V，存在環路。對 DAG，任一輪有多於一個入度0候選頂點，排序不唯一；每輪皆只有一個則唯一。
- DFS：進入頂點記錄 preorder，全部出邊處理完才記錄 finishing order（postorder）；DAG 的拓撲排序為 reverse postorder。一般圖需使用三色法偵測 back edge。拜訪時不必遵守入度限制，返回祖先不等於祖先已完成。
- 教學例：A→C、A→D、B→D、C→E、D→E，初始入度 A 至 E 為 0,0,1,2,2，Kahn 字母優先得到 ABCDE，不唯一。
- DFS 教學例：A→B、A→C、B→D、B→E，從 A 開始且鄰居字母優先，拜訪 ABDEC，完成 DEBCA，拓撲排序 ACBED。
- 鄰接串列配合一般佇列或 DFS，時間 O(V+E)，額外空間 O(V)。Kahn 若用最小堆維持字典序最小候選，時間 O(E+V log V)。
- 單字：topological sorting 拓撲排序、directed acyclic graph 有向無環圖、in-degree 入度、out-degree 出度、dependency 依賴關係、unique 唯一、valid order 合法順序、visiting order 拜訪順序、finishing order 完成順序、reverse postorder 反向後序、prerequisite 先決條件。
