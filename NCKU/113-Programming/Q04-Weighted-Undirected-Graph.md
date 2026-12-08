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
