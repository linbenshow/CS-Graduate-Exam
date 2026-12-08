# 中興115｜計算機組織與作業系統（甲組）

19題教學紀錄重編；不是逐字聊天匯出或官方答案。原卷未於此次上傳重新核對，歧義保留。第18、19題為問答/計算題的整理編號。

|題號|考點|推導答案|
|---|---|---|
|1|[管線深度](Q01-Pipeline-Depth.md)|A：Cycle Time（推導）|
|2|[單一記憶體埠](Q02-Structural-Hazard.md)|原討論預期 A：2N+3，但非普遍精確公式；依排程假設而異。|
|3|[IPC 與效能](Q03-IPC.md)|預期 B：增加管線階段可增加 IPC；can 的措辭有歧義。|
|4|[保留站與重新命名](Q04-Reservation-Station.md)|A（推導）|
|5|[雙層快取平均存取時間](Q05-Cache-AMAT.md)|C：1.75 cycles|
|6|[快取同調](Q06-MESI.md)|A：Core0 M，其餘 I|
|7|[系統呼叫](Q07-System-Call.md)|A、C、D（一般服務層級解讀）|
|8|[銀行家演算法](Q08-Bankers-Algorithm.md)|C：安全序列 P1 P3 P4 P0 P2。|
|9|[頁面置換](Q09-Page-Replacement.md)|重新驗算：FIFO=17、LRU=18、OPT=14 次。舊對話曾列 LRU18/FIFO17/OPT14；若有差異以本次追蹤為準，選項待原卷核對。|
|10|[頁表](Q10-Page-Table.md)|A、D（推導）|
|11|[虛擬記憶體、COW](Q11-Virtual-Memory.md)|C、D、E（推導）|
|12|[虛擬化](Q12-Virtualization.md)|C 最明確；A 在傳統 VM 抽象描述下有解釋空間。|
|13|[行程建立](Q13-Fork-Exec.md)|E：7（假設 fork/exec 成功）|
|14|[循環排程](Q14-Round-Robin.md)|B：17|
|15|[分頁位址計算](Q15-Paging-Address.md)|B(23) 可能是預期位元數；若問 frame 數量，2^23，嚴格可能 E。|
|16|[TLB 命中率](Q16-TLB.md)|嚴格 E：H>80%；80% 僅臨界值，可能預期 D。|
|17|[缺頁率與 EAT](Q17-Page-Fault.md)|B：40079.7 ns|
|18|[快取寫入策略](Q18-Cache-Write-Policy.md)|(a) WT/WB (b) WA/NWA (c) WT+NWA 為常見答案。|
|19|[四發射超純量 IPC](Q19-Superscalar-IPC.md)|約0.741（假設停滯不重疊且基準四發射）|

[複習總表](REVIEW.md) · [單字集](VOCABULARY.md)
