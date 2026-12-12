# Q14 Comparison Sorting Lower Bound
來源：成大113程式設計官方原卷，PDF第11頁（印刷第10頁），https://exam.lib.ncku.edu.tw/exam/EC24_113_2.pdf#page=11 。已實際查看官方掃描頁。10%申論題，無選項。
原題：Given a sequence of n numbers, what is the lower bound for sorting algorithms employing comparison and exchange operations?
中文：給定包含n個數字的序列，使用比較與交換操作的排序演算法，其下界為何？
## 解法
考慮n個相異鍵值的所有n!種相對排列。在一般確定性比較排序模型中，每個比較至多產生兩個結果（相異鍵值），以二元決策樹表示；內部節點是比較，葉節點代表輸入元素的一個排序排列（位置的重排）。正確排序需要至少n!個葉節點。若最壞比較次數為h（以邊數計高度），二元樹至多2^h葉，故2^h>=n!，h>=ceil(log2(n!))。
log2(n!)=sum_{k=1}^n log2(k)。上界<=n log2 n；下界取最大的floor(n/2)項，每項>=log2(n/2)，因此>=floor(n/2) log2(n/2)。所以 log2(n!)=Theta(n log n)，最壞比較次數下界 Omega(n log n)。每次比較為常數成本時亦為時間下界。
n=3時六種相對順序，至少6葉，高度至少3；n=4時24葉，高度至少5。高度下界不保證每個n都能達到。
Heap Sort可用比較與交換達到最壞O(n log n)，因此最佳可達的最壞漸近階數為Theta(n log n)。
注意：不是每一筆輸入都必須n log n比較；非比較排序（Counting/Radix Sort）不受此模型下界限制；交換次數本身也不能直接宣稱有此下界。一般比較排序決策樹不同於遞迴呼叫樹；前者表示比較結果與可能輸入，後者表示子問題依賴。
## Vocabulary
lower bound 下界；employ 採用；comparison 比較；exchange 交換；decision tree 決策樹；permutation 排列；factorial 階乘；distinct 相異；at least 至少；at most 至多；worst case 最壞情況。
