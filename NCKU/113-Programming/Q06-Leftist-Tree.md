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

## 自編變化題：空右子樹與回溯交換

初始樹 3(6(9(14,16),12),5(8,-))，根層級1，s(NULL)=0，相等不交換。Delete Min 後 merge(5,6)：5 的右子樹為 NULL，因此 merge(NULL,6)=6，不能丟掉6。原左8的s=1，右6的s=2，違反左偏性質，交換整棵左右子樹。結果 5(6(9(14,16),12),8)。新根5，右子樹1個節點，12在level3，根到NULL最短2邊。若左s小於右s，交換左右子樹。

英文：the node that will become the new root 將成為新根的節點；smaller than 小於，smallest 最小的；what operation is required 問所需操作而非數量；to maintain the leftist property 為了維持左偏性質；number of edges 邊數。

## 基礎重測：s-value 與左偏性質

自編樹 2(5(8(15,-),-),7(10,12))，s(NULL)=0。s(5)=1，s(7)=2，根左s<右s，違反左偏性質。交換整棵左右子樹，得到 2(7(10,12),5(8(15,-),-))，根s=2，符合最小堆積及左偏性質。

英文：Does the root satisfy the leftist property? 根是否符合左偏性質？satisfy=符合、滿足。What operation is required to restore the leftist property at the root? 問恢復根節點左偏性質所需的操作。restore=恢復，maintain=維持，violate=違反；at the root 限定根節點。

## 遞迴 Merge 重測解法

自編樹 A=3(8(15,-),10)，B=5(9,12)。遞迴 merge(3,5)→merge(10,5)→merge(12,10)→merge(NULL,12)。回溯時10左s=0右s=1，交換；5左右s=1，不交換；3左s=1右s=2，交換。結果3(5(9,10(12,-)),8(15,-))。左子樹4節點，根s=2，12在level4，交換共2次（10與3）。相等不交換。

英文：how many times=幾次；how much time=多少時間；during=在…期間；after merging=合併後；resultant tree=最終產生的樹；s-value of the new root 問根本身而非兩子樹。

## 分階段 Merge：右子樹與另一棵完整樹

自編 A=2(6,8)，B=4(7,11)。遞迴：merge(2,4)→merge(8,4)→merge(11,8)→merge(NULL,11)。回溯時8的左s=0右s=1，交換；4的左7與右8均s=1，不交換；2的左6 s=1、右4 s=2，交換。最終2(4(7,8(11,-)),6)，根s=2，交換共2次（8、2）。遞迴合併的是較小根的右子樹與另一棵完整樹，不是兩棵樹的右子樹。

英文：Which two subtrees will be merged recursively next? 接下來哪兩棵子樹將被遞迴合併？At which node will the first swap occur during the merge operation? 合併期間第一次交換發生在哪個節點？occur=發生，next=接下來，recursively=以遞迴方式，new root=新根節點。

## 完整整合練習：遞迴終止與交換順序

自編 A=3(6,9)，B=5(8,12)，s(NULL)=0，相等不交換。遞迴 merge(3,5)→merge(9,5)→merge(12,9)→merge(NULL,12)。回傳12後，節點9交換 NULL 與12；節點5左右s均為1，不交換；節點3左s=1右s=2，交換6與以5為根的完整子樹。最終3(5(8,9(12,-)),6)，根s=2。交換發生的父節點順序為9→3，不能與被交換的子樹根值混淆。所有6個節點保留。

補充終止條件例：merge(7,9(13,15))→merge(NULL,9(13,15))，回傳完整9子樹，接到7右側，再交換7的左右子樹。NULL 終止遞迴，不應繼續搜尋另一棵樹。
