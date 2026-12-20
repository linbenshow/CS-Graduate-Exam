# 中興114 資料結構與演算法｜解析

自行推導，非官方答案。以原卷選項與數據核對。

## Part 1
|題|答案|關鍵推導|
|---|---|---|
|1|C|Counting sort 計數而非比較，O(n+k)；一般比較排序下界 Ω(n log n)。|
|2|B|Merge sort 最壞 O(n log n)；其餘三者最壞 O(n²)。|
|3|D|題意指背包類最佳化，選 DP。0/1 背包每個物品最多一次。|
|4|A|Bellman-Ford 允許負邊，V-1 輪鬆弛且額外一輪偵測可達負環，O(VE)。|
|5|B|敘述1、2、3真；Halting Problem 不可判定，不屬於 NP。|
|6|D|Rabin-Karp 用 rolling hash；相同 hash 仍需字元比對。KMP 用 LPS；Boyer-Moore 從右端比對並跳躍。|
|7|A|[3,9,10,27,38,43,82]。合併兩個已排序序列至多 m+n-1 次比較。|
|8|B|最大20：A+C+D 重量5+1+3=9、價值10+3+7=20。|
|9|B|DFS 遇到仍在遞迴堆疊的祖先（灰色）就是 back edge；已完成的黑色節點不能據此判斷有環。|
|10|A|DAG 可能不只一種拓撲序。Kahn 用入度0；DFS 反轉完成順序。|
|11|A|一般 push O(1)，動態陣列需擴容時最壞 O(n) 而攤銷 O(1)。|
|12|B|prev 與 next 可雙向走訪；索引或搜尋仍 O(n)，已知節點刪除 O(1)。|
|13|B|按題意預期中間值50較靠近根。平衡本身不保證根一定是50，若未知實際樹形則不能嚴格斷定。|
|14|A|Undo 用 Stack，LIFO。|
|15|C|負載因子 n/m 接近1，linear probing 碰撞與探查次數上升；最壞 O(n)。|
|16|B|分裂滿節點並提升中位鍵；根分裂時樹高增加。|
|17|A|紅黑樹維持 O(log n) 高度，插入 O(log n)。|
|18|A|旋轉及重新著色；紅父紅子且叔紅時重著色，叔黑時旋轉與重著色。|
|19|B|保留一空格且 rear 指向下一個插入位置時，full=(rear+1)%size==front，empty=rear==front。|
|20|B|BFS 用 Queue FIFO；DFS 用 Stack 或遞迴。|

### 核心補充
- 排序穩定性：標準 Bubble、Insertion、Merge 穩定；Selection、Heap 通常不穩定。標準陣列 Bubble/Insertion/Selection/Heap 原地，Merge 通常另需 O(n)。
- DP：dp[i][w]=max(dp[i-1][w],v_i+dp[i-1][w-w_i])（能放入時），否則沿用上一列。1D 的0/1背包容量由大到小掃，避免同物品重複選。
- Dijkstra 選未定案中最小距離頂點，需非負權；Prim 選跨越樹內外的最小邊；Kruskal 全域排序邊並用 Union-Find 排除環。
- Rabin-Karp 視窗 n-m+1（n≥m），滾動雜湊更新 O(1)，最壞 O(nm)。KMP mismatch 時 j=LPS[j-1] 而不是直接移動 i。
- BST 高度若以邊計算，根深度0；搜尋比較次數為深度+1。刪兩子節點取右子樹最小或左子樹最大。Inorder 是左根右，Postorder 左右根。
- B-tree 階數 m 定義為最多 m 子節點時，最多 m-1 鍵；非根至少 ceil(m/2) 個子節點（內部節點），葉同深度。
- 紅黑樹：根與 NIL 黑，紅節點不能接紅子，每條至 NIL 的路徑黑高相同。
- Linear probing: (h(k)+i)%m；Quadratic: (h(k)+c1*i+c2*i²)%m；Double hashing: (h1(k)+i*h2(k))%m，步長需與 m 互質以遍歷全表。

## Part 2
1. 依結束時間排序 A B C E D F（結束時間3,5,6,7,8,9），選 A C D F，共4；選最早結束能保留最多後續可用時間，同時刻結束與開始可相接。排序 O(n log n)，已排序 O(n)。
2. 第一輪 [3,7,1,6,5,8,9]；第二輪 [3,1,6,5,7,8,9]。標準兩輪比較6+5=11次。
3. 20 的中序後繼25。刪除後右子樹根25，左子17、17的右子19。後序 [8,12,10,19,17,25,15]。
4. 選 BC(1)、AC(2)、DE(2)、BD(3)，共 8；兩條權重2的邊可交換選取次序。MST 必須 V-1=4條邊。
5. 先 append 到 index 7：[1,3,2,10,7,6,9,4]；parent=floor((i-1)/2)=3，4<10 交換為 [1,3,2,4,7,6,9,10]。新 parent index1 值3，4≥3 停止。最壞 O(log n)。
6. 維護連續 storage、size、capacity。滿時倍增重新配置、移動既有元素、釋放舊空間。C 的 malloc/realloc/free 與 C++ new[]/delete[] 不可混用。索引位址 base+i*sizeof(T) 為 O(1)。任意位置插入刪除需平移，最壞 O(n)；尾端 append 不擴容 O(1)，擴容 O(n)，倍增的總搬移 1+2+4+...<2n，所以 n 次 append 總 O(n)，每次攤銷 O(1)。倍增減少搬移但保留額外容量。
