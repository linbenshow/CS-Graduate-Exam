# Q06 Height-based Leftist Tree

來源：[成大113程式設計官方原卷，印刷第4頁](https://exam.lib.ncku.edu.tw/exam/EC24_113_2.pdf#page=5)，已實際檢視掃描圖。題幹及選項以下採改述，逐字英文見原卷。答案為推導，非官方解答。

## 原圖
括號依序為左、右子樹，- 為 NULL：4(9(16(18(22,-),21),14(17,-)),7(10(15,12),16))。兩個16為不同節點。

## 定義與解法
s(NULL)=0，s(x)=1+min(s(left),s(right))；左偏性質 s(left)>=s(right)。最小堆積性質 parent<=child。Delete Min 刪除根4後 merge(9,7)。較小根7保留，merge(16,9)；較小根9保留，merge(14,16)；14的右空子樹接16，與左17的s均為1，不必交換；9的左右s均為2，不必交換；7原左10的s=2，右9的s=3，必須交換。

最終：7(9(16(18(22,-),21),14(17,16)),10(15,12))。程式驗算12節點、右子樹3節點、根s=3、堆積及左偏性質均成立。

## 選項
A 右子樹7節點：錯，只有10、15、12。B 值15位於level 3：根為level 1時正確；根為level 0時15在level 2。C 根到external node最短路徑2邊：錯，3邊，NULL也須算入。D 值16位於右子樹：錯，兩個16均在左子樹。E 以上皆非：依root level 1慣例答案B；若level從0開始則E。原卷未在本題指定level起點，應查課程定義；非官方答案。相等rank採不交換的標準merge；若採相等也交換則樹形可能不同。

## 英文
After deleting... 操作完成後；the node containing 15 = the node that contains 15，現在分詞修飾名詞；the number of nodes in the right subtree of the root 根的右子樹節點數；shortest path from A to B 從A到B最短路徑；external node 外部空節點，非leaf node。level與depth須確認起算慣例。
