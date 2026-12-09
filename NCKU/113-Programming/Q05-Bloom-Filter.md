# Q05 Bloom Filter

來源：[成大113程式設計原卷](https://exam.lib.ncku.edu.tw/exam/EC24_113_2.pdf#page=4)，印刷第3–4頁，已檢視兩頁掃描圖。以下為忠實題意改述與推導，非官方解答或逐字原文。

## 題目條件
m=15，index 0–14，bits=[1,1,0,1,1,1,1,1,0,1,0,0,0,1,0]。f1(k)=3k mod m；f2(k)=(2k+1) mod m；f3(k)=k² mod m。

## (i) 選項分析
- A 插入12不改變位元：錯，索引6,10,9，原值1,0,1，索引10改為1。
- B 刪除2時清除4,5,6：錯，索引6,5,4，但標準 Bloom filter 不支援直接清零刪除，可能造成其他元素 false negative。
- C 查詢15回答yes：對，索引0,1,0 全為1，代表可能存在。
- D 查詢8回答yes：錯，索引9,2,4，原值1,0,1。
- E 以上皆非：錯。答案 C。

## (ii) 最佳雜湊函式數量
n=5,m=15。標準獨立均勻雜湊近似 p=(1-exp(-hn/m))^h，h_opt=(m/n)ln2=3ln2≈2.079，實務整數約2。原題問理想最佳數量，選項 C。此公式為理想模型近似，非保證題目特定雜湊函式獨立均勻。

## 核心觀念
插入：各雜湊位置設1；查詢：任一0則一定不存在，全1則可能存在。標準無刪除 Bloom filter 無 false negative，但可能 false positive。Counting Bloom Filter 以計數器支援合法刪除（須知道元素確實已插入）。

## 英文
Assume that + 子句：假設；where：公式中的「其中」；indices：index 複數；when inserting：當插入時；are not changed：未被改變；to minimize：為了最小化；optimum number：最佳數量；query for：查詢；false positive probability：偽陽性機率。
