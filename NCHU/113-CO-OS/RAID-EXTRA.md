# RAID 延伸補充（非本輪測驗）

Striping：分散資料提高平行 I/O；Mirroring：複製資料以便備援；Parity：用冗餘檢查資訊復原故障資料。

|類型|原理|容錯|
|---|---|---|
|0|區塊分條，無備援|0|
|1|鏡像複製|雙碟鏡像容忍1顆|
|2|位元分條與 Hamming ECC|依編碼配置|
|3|位元組分條＋專用 parity|1顆|
|4|區塊分條＋專用 parity；小寫入可能造成 parity 磁碟瓶頸|1顆|
|5|區塊分條＋分散單重 parity|1顆|
|6|區塊分條＋分散雙重 parity（獨立冗餘資訊）|2顆|
|7|歷史上的 Storage Computer 專有架構，大量快取、非同步 I/O 與專用 parity|依專有實作|
|8、9|無通行的通用標準級別|無統一定義|
|10 (1+0)|先做每組鏡像，再跨鏡像組分條|至少容忍1顆；同組兩顆故障可能失效|

容量例：4 顆等容量 1TB 磁碟，RAID0=4TB，RAID5=3TB，RAID6=2TB，雙碟鏡像組的 RAID10=2TB（未扣除格式化與控制器保留空間）。RAID 01 是先分條再鏡像，不等同 RAID10。RAID 不是備份，無法單靠冗餘防止誤刪或所有災害。

參考：[SNIA DDF v2.0](https://www.snia.org/sites/default/files/SNIA_DDF_Technical_Position_v2.0.pdf)、[IBM RAID 技術總覽](https://www.redbooks.ibm.com/redpapers/pdfs/redp5234.pdf)、[NASA 1993 RAID 7 disk array](https://ntrs.nasa.gov/citations/19930021273)。
