# Q11 Recursive matrix procedure / Master theorem
來源：成大113程式設計官方原卷 PDF 第10頁（印刷第9頁），https://exam.lib.ncku.edu.tw/exam/EC24_113_2.pdf#page=10 。本次已實際檢視掃描頁。Part II Q11 為10%申論題，無選項。
n 為2的次方，每個矩陣分為四個 n/2 × n/2 子矩陣。
原題遞迴：
C11=F(A11,B11)+F(A12,B21)
C12=F(A11,B12)+F(A12,B22)
C21=F(A21,B11)+F(A22,B21)
C22=F(A21,B12)
n=1 時純量相乘。注意 C22 只有一次呼叫，非標準矩陣乘法，亦非 Strassen。
7次遞迴，每次規模n/2；3次子矩陣加法，每次(n/2)^2 個純量加法。標準RAM模型下 T(n)=7T(n/2)+Θ(n²)，T(1)=Θ(1)。
Master theorem: a=7,b=2,f(n)=Θ(n²); log₂7≈2.807>2，case 1，ε=log₂7−2>0。因此 T(n)=Θ(n^(log₂7))。
遞迴樹第i層成本 Θ(n²(7/4)^i)，深度log₂n，葉數7^(log₂n)=n^(log₂7)，幾何級數由底層主導。
英文：matrix 矩陣；matrices 複數；partition into 分割成；invoke 呼叫；asymptotic tight bound 漸近緊確界；sufficiently small 足夠小；recurrence 遞迴關係式。
