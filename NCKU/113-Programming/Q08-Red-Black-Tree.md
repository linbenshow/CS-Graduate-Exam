# Q08 Red-Black Tree（紅黑樹）
官方原卷：https://exam.lib.ncku.edu.tw/exam/EC24_113_2.pdf#page=6 （印刷頁5、6，PDF頁6、7，已檢視兩頁截圖）。黑印刷代表黑節點，白代表紅節點。
初始樹：30B(12R(5B(2R,10R),25B),70R(36B(32R,47R),90B(81R,-)))。
插入62R：路徑30→70→36→47→右。父47、叔32均紅，改黑，祖36改紅；向上檢查36，父70、叔12均紅，改黑，祖30改紅；最後根30改黑。無旋轉。
結果30B(12B(5B(2R,10R),25B),70B(36R(32B,47B(-,62R)),90B(81R,-)))。程式驗證 BST、紅紅限制及黑高均成立。
A 樹形相同但62黑，黑高不一致；B 本身可為合法紅黑樹但非標準插入結果；C 47、62紅紅違規；D 黑高不一致；E 為標準插入推導答案。未取得官方答案。
規則：新節點紅，父黑停止；父紅叔紅則父叔黑、祖紅，向上檢查；父紅叔黑依 LL/RR/LR/RL 旋轉並重新著色；根最後設黑。NIL黑；所有到NIL路徑黑高一致。
英文：given 給定；where 補充說明「其中」；indicate 表示；after inserting 插入後；recoloring 重新著色；rotation 旋轉；uncle 叔節點；grandparent 祖父節點；black height 黑高；red-red violation 紅紅違規。
