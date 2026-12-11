# Q12 Matrix Chain Multiplication
官方原卷 PDF 第10頁，印刷第9頁：https://exam.lib.ncku.edu.tw/exam/EC24_113_2.pdf#page=10
已實際檢視原卷。10%申論題，無選項。六層神經元數 10,6,12,5,50,3。題目只有線性加權總和，無 activation/bias。以標準純量乘法計數，輸入向量也必須納入矩陣鏈。
使用行向量 x^T (1×10)，依序乘 W1(10×6), W2(6×12), W3(12×5), W4(5×50), W5(50×3)。依序從左到右需 60+72+60+250+150=592 次。DP 維度 p=[1,10,6,12,5,50,3]。m[i,i]=0; m[i,j]=min_{i<=k<j}(m[i,k]+m[k+1,j]+p[i-1]p[k]p[j]).
DP table (1-based): [[0,60,132,192,442,592],[0,0,720,660,3160,1326],[0,0,0,360,1860,1146],[0,0,0,0,3000,930],[0,0,0,0,0,750],[0,0,0,0,0,0]].
最小值 592，以 DP 枚舉所有分割驗算。若權重可事前預計算且不計成本，每筆輸入另有不同成本；原題未給此假設。不可直接假定有非線性激活函數。
英文：fully connected 全連接；neuron 神經元；weight 權重；connection 連接；minimum number of multiplications 最少乘法次數；parenthesization 括號化；scalar multiplication 純量乘法；transpose 轉置。
