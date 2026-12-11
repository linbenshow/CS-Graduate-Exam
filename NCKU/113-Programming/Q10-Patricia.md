# Q10 Binary Trie / Patricia
官方原卷：https://exam.lib.ncku.edu.tw/exam/EC24_113_2.pdf#page=8
已實際檢視 PDF 第8、9頁（印刷第7、8頁）；Part I 最後一題，Part II 從Q11開始，佔50%。
資料鍵：0000、0010、0011、1000、1100、1101。位元從左至右編號1至4。
分支位置：全體 bit1；0群 bit3（跳過共同bit2=0）；001群 bit4；1群 bit2；11群 bit4（跳過共同bit3=0）。
採本題帶回指的 Patricia，index0 是入口；向下 index 嚴格增加，遇 index <= 前一節點即停止並比較完整鍵值。
A 的指標（節點: index, 左0, 右1）：
0000: 0, 入口連1000
1000: 1, 0011,1100
0011: 3, 0000,0010
0010: 4, 0010,0011
1100: 2, 1000,1101
1101: 4, 1100,1101
六筆鍵皆可正確查得（已程式驗算）。B 位元位置錯誤；C 將0010與1101放在各自父節點的左分支，而對應位元應為1；D 除方向錯誤外，最後分支編號3也不正確。
推導答案 A，未取得官方答案。
英語：binary trie 二元前綴樹；Patricia 壓縮前綴樹；can be transformed 可以被轉換；considering 考慮；transformation result 轉換結果；bit index 位元位置；back pointer 回指指標。
