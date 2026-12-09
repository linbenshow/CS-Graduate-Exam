# Q04 Weighted Undirected Graph

來源：[成大113程式設計官方原卷](https://exam.lib.ncku.edu.tw/exam/EC24_113_2.pdf)，印刷第2–3頁，已實際檢視。以下為推導答案，非官方解答。

## 原圖資料
16頂點 A–P，23條無向邊：AC3 AD5 BE8 CD8 CI9 DE7 DJ6 EF10 FG11 FJ4 FK14 GK9 GL15 HI2 HM4 IM5 IN1 IJ13 JO1 KL12 KO2 LP3 OP5。

## (i) DFS/BFS
A: DFS 前綴 A C I N M H 後不能接 D，因回溯至 I 仍須走訪 J。B: BFS 從 A 出發，C/D 必須先於 I。C: DFS B E F K 合法。D: BFS B E F 後必須先走訪 D，不能先 K。答案 C。

## (ii) Maximum cost spanning tree
Kruskal 依權重遞減選邊，避免環，選滿15條。程式以 union-find 驗算選取 GL15 FK14 IJ13 KL12 EF10 CI9 BE8 CD8 DE7 AD5 IM5 OP5 HM4 LP3 IN1，總和119。
A: F degree=2（EF、FK），錯。B: 118錯。C: OP在樹中，正確。D: A→D→E→F→K→L→P→O 共7條邊，錯。答案 C。

## 英文文法
When performing... 當執行…時；the next node to visit 下一個要走訪的節點（不定詞修飾 node）；can be 可能是，不是 must be 必須是；after visiting 在走訪後；after generating 在建立後。degree of a node 節點度數；number of edges on the path from A to O 從 A 到 O 路徑的邊數（非權重總和）。resultant 最終產生的；maximum 最大，minimum 最小。

## 考點
DFS stack/recursion，BFS queue，鄰接串列 O(V+E)，皆不以權重決定一般走訪順序。Kruskal O(E log E)，生成樹連通無環且有 V−1 條邊。

## 自編變化題解法與英文閱讀

圖：AB8 AC3 BD7 CD5 DE6 BE2 CF4 EF1。
1. Degree(D)=3（B、C、E）。
2. DFS 前綴 A B D C 合法；can C be the next node to visit after visiting A, B, and D? 問走訪 ABD 之後下一個是否可以是 C，並非 C 走訪 ABD。
3. BFS 從 A 出發，B、C 距離1，D、E、F 距離2，因此 D 不可早於 C。can D be visited before C? 為被動語態，問 D 是否可在 C 之前被走訪。
4. 最大生成樹選 AB、BD、DE、CD、CF，總成本 30。仍須驗證不成環且包含所有頂點。
5. 生成樹邊數 V−1=5。resultant 表最終產生的；How many edges are there in ...? 問範圍內有多少條邊。

英文補充：can + 主詞 + be + 過去分詞 為帶情態助動詞的被動問句；after/before 表事件先後。to visit 修飾 node，visit 的執行者是搜尋程序，不是被走訪的頂點。

## 弱點練習：Kruskal 當下狀態與時間副詞

自編圖：AB10 AC9 BC8 BD6 CD5。
- DFS A→B→C→D 合法。immediately after visiting 表緊接在走訪之後，不只是 after 的先後限制。
- 選取 AB、AC 後，BC 是當下唯一會成環的未選邊；CD 此時不成環。後續選 BD，CD 才會成環，但已選滿 V−1 條邊即可停止，不必再檢查 CD。區分當下狀態和最終未選邊。
- 最大生成樹 AB、AC、BD，總成本 25。
- total cost of the resultant maximum spanning tree：最終產生的最大生成樹的總成本。
- Which edge must be skipped after selecting ...?：選取……之後，哪條邊必須被跳過？must be skipped 為情態助動詞加被動語態。

## 英文補充：If 條件句與生成森林

If edge (C,D) is added to the current spanning forest, will a cycle be formed? 如果將CD加入目前生成森林，是否形成環？is added在if內表示假設，不是已完成。當已選AB、AC且D孤立，加入CD不成環。生成森林可有多個連通分量，V-k條邊；生成樹連通且V-1條邊。
