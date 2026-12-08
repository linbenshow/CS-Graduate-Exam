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
