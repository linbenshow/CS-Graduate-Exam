# Q03 Tree Traversal 樹的走訪

來源：[成大113官方原卷](https://exam.lib.ncku.edu.tw/exam/EC24_113_2.pdf)，印刷第2頁，已檢視原卷。以下為題意整理與推導，非官方解答。

## 題意
給定 postfix: Z P C L Y K S W R Q；infix: Z Y P L C Q K R W S。求 (i) level-order (ii) preorder。

## 觀念
Preorder 根左右；Inorder 左根右；Postorder 左右根；Level-order 逐層由左至右（Queue/BFS）。後序最後一項是根，中序以根分割左右子樹，再依子樹節點數切分後序並遞迴。

## 還原
根 Q。左 inorder Z Y P L C，postorder Z P C L Y；右 inorder K R W S，postorder K S W R。左根 Y，左子 Z，右子 L（左 P、右 C）；右根 R，左 K，右 W（右 S）。

```text
        Q
      /   \
     Y     R
    / \   / \
   Z   L K   W
      / \     \
     P   C     S
```

## 答案（程式驗算）
(i) B: Q, Y, R, Z, L, K, W, P, C, S

(ii) A: Q, Y, Z, L, P, C, R, K, W, S

## 陷阱
此題非 BST，不可按字母大小決定左右。後序最後一個才是根。節點鍵互異時中序加後序可唯一還原；單一走訪一般不足。重建可用索引映射達 O(n)，額外遞迴堆疊 O(h)。

## 單字
traversal 走訪；preorder 前序；inorder 中序；postorder 後序；level-order 層序；prefix 前序形式；infix 中序形式；postfix 後序形式；reconstruct 重建；recursive 遞迴的；leaf node 葉節點；pattern 模式；result 結果。

## 變化題：基本二元樹

- Postorder: D E B F G C A
- Inorder: D B E A F C G

解法：根 A；左子樹根 B，左右子 D、E；右子樹根 C，左右子 F、G。
Preorder: A B D E C F G；Level-order: A B C D E F G。

此例為對稱二元樹。延伸複習應測試不對稱樹、單一子節點的左右方向及遞迴分割，不能用字母順序推斷樹的形狀。

## 進階變化題：不對稱二元樹

Inorder: D B H E A C F G

Postorder: D H E B G F C A

根 A；B 為左子，C 為右子；B 的左右子為 D、E；E 的左子為 H；C 的右子為 F；F 的右子為 G。

Preorder: A B D E H C F G；Level-order: A B C D E F H G。

重點：單一子節點的左右方向由 inorder 判斷，不能只靠 preorder、postorder 或 level-order。局部 inorder H E、postorder H E 表示 H 是 E 的左子；inorder C F G、postorder G F C 表示 C 的右子為 F，F 的右子為 G。

## 英文讀題文法：of 與選擇問句

A of B 通常翻成 B 的 A。Is H the left or right child of E? = H 是 E 的左子節點還是右子節點？H 是主詞，E 是參照的父節點；left or right 是要求選擇的方向。The height of the left subtree of A = A 的左子樹的高度。

比較：Is A the parent of B? 問 A 是否為 B 的父節點；Is A the child of B? 問 A 是否為 B 的子節點。What is the parent of A? 問 A 的父節點是誰。Which node is the right child of A? 問哪個節點是 A 的右子節點。

教學應區分英文題意誤讀與資料結構觀念錯誤；可先要求翻譯問句，再獨立解題，不以選項錯誤直接推定樹圖錯誤。

## 英文補充：巢狀修飾與 leaf/left

What is the parent of the right child of A? = A 的右子節點的父節點是誰？可類比 parent(rightChild(A))，由內向外理解；若右子存在，結果為 A。What is the number of leaf nodes in the right subtree of C? = C 的右子樹中有多少葉節點？leaf 是葉，leaf node 是沒有子節點的節點；left 是左，left child 是左子節點。number of 表數量，in 表所在範圍。翻譯時先找所求核心名詞，再處理 of/in 修飾。

## 英文補充：of + V-ing

What is the time complexity of inserting a node into a binary search tree? = 將一個節點插入二元搜尋樹的時間複雜度是多少？of 為介系詞，可接名詞或動名詞。inserting a node into a binary search tree 是名詞性結構，修飾 time complexity。insert/inserting/insertion 分別為動詞、ing 形式及名詞。into 表示進入的目的地。time complexity 與 space complexity 分別是時間與空間複雜度。

注意 height 的定義可能採邊數或節點數，依題目約定。

## 英文補充：一字多義與資料結構術語

- the process of allocating memory to a program：將記憶體配置給程式的過程。process 在此為過程；OS 中可指行程，作動詞則為處理；thread 為執行緒。program 為程式，project 為專案。
- the cost of inserting an element into a heap：將元素插入堆積的成本。element 為元素，node 為節點，key 為鍵值。
- searching for a key in a linked list：在鏈結串列中搜尋鍵值。linked list 不是 array（陣列）。
- delete a node from a BST：從二元搜尋樹刪除節點；insert an element into a heap：將元素插入堆積；allocate memory to a program：將記憶體配置給程式。注意 from、into、to 的不同關係。

## 英文補充：SVO 與比較句型

- Which process allocates memory to a program? = 哪個行程將記憶體配置給程式？Which process 是主詞、allocates 是動詞、memory 是受詞、to a program 是接受對象。此處只分析英文語意，非 OS 記憶體配置架構的技術斷言。
- What is the difference between a process and a thread? = 行程與執行緒之間有什麼差異？difference 為名詞；different 為形容詞；differ 為動詞。between A and B 為整組比較結構。
- Compare A with B = 比較 A 與 B；How does A differ from B? = A 與 B 有何不同？
- Replace A with B = 用 B 取代 A。讀題時先找主詞、動詞、受詞，再判斷介系詞所指的來源、目的地或接受者。

## 英文補充：修飾對象與考試指令

- Which component executes the instructions of a program? = 哪個元件執行一個程式的指令？of a program 修飾 instructions，而非 component。
- Describe the process of deleting the root of a max heap. = 請描述刪除最大堆積根節點的過程。Describe 為祈使句指令；不是 What is 問句。回答需敘述操作步驟。
- The operating system allocates memory to each process. = 作業系統將記憶體配置給每個行程。
- How does a linked list differ from an array? = 鏈結串列與陣列有何不同？與 What is the difference between a linked list and an array? 的核心問題相同。

常見考試指令：describe 描述、explain 解釋原因或原理、define 定義、compare 比較、calculate 計算、determine 求出或判定、list 列舉、prove 證明、derive 推導、illustrate 圖解或舉例、justify 說明理由、implement 實作。
