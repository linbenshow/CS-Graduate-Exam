# Q02 Heap

[官方原卷](https://exam.lib.ncku.edu.tw/exam/EC24_113_2.pdf)，印刷第1–2頁。以下為題意重述及推導，非官方解答。

## 題意
依序插入 20,5,10,18,4,22,11,32,21；(i) 最大堆積中5的層級；(ii) 最小堆積的正確敘述；(iii) SMMH 的正確敘述。

## Max Heap / Min Heap
堆積是完全二元樹。最大堆積父鍵≥子鍵；最小堆積父鍵≤子鍵。逐一插入時先放入下一空位，再向上交換直到滿足堆積性質。

Max heap（逐一插入）：32, 22, 20, 21, 4, 10, 11, 5, 18。5 位於第4層，(i) D。

Min heap（逐一插入）：4, 5, 10, 20, 18, 22, 11, 32, 21。11 在右子樹，18 在左子樹，根為4，21 在第4層，因此 (ii) E。

SMMH 根通常為空，左右兄弟依序為小值、大值，且子孫介於對應邊界。先前教學推測 (iii) A，尚未重新驗證完整 SMMH 操作，不視為確定答案。

## 延伸練習
Insert a new node containing the key 25 into the above max heap. Determine its final position after restoring the heap property.

請找初始位置、第一個比較的父節點、交換順序與最終位置。此為自編練習，非原題。

解法：25 插入 index 10（4 的左子節點），依序與 4、22 交換，遇到 32 停止。索引路徑 10→5→2，最終位於第2層。最終陣列：[32,25,20,21,22,10,11,5,18,4]。

1-based index：parent=floor(i/2)，left=2i，right=2i+1。插入、刪除根 O(log n)，任意搜尋 O(n)，讀取根 O(1)，bottom-up build heap O(n)。

## 陷阱
Heap 不等於 BST；兄弟之間不要求大小排序；逐一插入與 bottom-up heapify 可能產生不同的合法堆積。插入 O(log n)。

[單字集](VOCABULARY.md)
