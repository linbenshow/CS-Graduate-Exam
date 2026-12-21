"""從各卷的原卷與筆記題號重建單字表。僅需 Python 3.9 以上版本。"""
import argparse
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# 目錄、簡稱、卷名、範圍、題數
PAPERS = [
    ("NCHU/113-DS-ALGO", "興113資", "中興113 資結與演算法", "A1–20、B1-1 至 B1-6、B2-1 至 B2-2", 28),
    ("NCHU/113-CO-OS", "興113計", "中興113 計組與作業系統", "Q1–19", 19),
    ("NCHU/114-DS-ALGO", "興114資", "中興114 資結與演算法", "P1-1 至 P1-20、P2-1 至 P2-6", 26),
    ("NCHU/115-CO-OS", "興115計", "中興115 計組與作業系統", "Q1–19", 19),
    ("NCHU/115-Math", "興115數", "中興115 離散數學與線性代數", "Q1–9", 9),
    ("NCKU/113-Programming", "成113程", "成大113 程式設計", "Q1–15", 15),
    ("NCKU/113-Math", "成113數", "成大113 計算機數學", "Q1–10", 10),
]


def parse_ids(value):
    return set() if value == "—" else set(value.split("、"))


def build():
    outputs = {}
    terms = {}
    sources = defaultdict(list)
    index = []
    for folder, code, name, scope, size in PAPERS:
        path = ROOT / folder / "VOCABULARY.md"
        intro, sep, body = path.read_text(encoding="utf-8").partition("|---|---|---:|---:|---|---|---|\n")
        if not sep:
            raise ValueError(f"找不到欄名 {path}")
        entries = {}
        for line in body.splitlines():
            if not line.strip():
                continue
            word, zh, _, _, exam, note, info = [c.strip() for c in line.strip().strip("|").split("|")]
            key = " ".join(word.casefold().split())
            if not key or key in entries or not zh:
                raise ValueError(f"欄位空白或單字重複 {path} {word}")
            a, b = parse_ids(exam), parse_ids(note)
            count = len(a | b)
            if not count and info == "—":
                raise ValueError(f"缺少來源 {path} {word}")
            if key in terms and terms[key][1] != zh:
                raise ValueError(f"請先整合各卷的中文釋義 {word}")
            terms[key] = (word, zh)
            entries[key] = (count, f"|{word}|{zh}|{count}|{max(0,count-1)}|{exam}|{note}|{info}|")
            sources[key].append((code, count, len(a)))
        keys = sorted(entries, key=lambda k: (-entries[k][0], k))
        outputs[path] = intro + sep + "".join(entries[k][1]+"\n" for k in keys)
        index.append(f"|{code}|[{name}]({folder}/VOCABULARY.md)|{scope}|{size}|{len(keys)}|")
    rows = []
    for key, groups in sources.items():
        word, zh = terms[key]
        count = sum(item[1] for item in groups)
        exam = sum(item[2] for item in groups)
        papers = sum(item[1] > 0 for item in groups)
        trace = "、".join(code for code, n, _ in groups if n)
        if not trace:
            trace = "、".join(code+"（通用）" for code, _, _ in groups)
        row = f"|{word}|{zh}|{count}|{max(0,count-1)}|{papers}|{exam}|{trace}|"
        rows.append((count, papers, exam, key, row))
    rows.sort(key=lambda x: (-x[0], -x[1], -x[2], x[3]))
    header = [
        "# 資工考試累積單字集", "",
        f"共 **{len(terms)}** 個單字與片語，涵蓋 **{len(PAPERS)}** 份試卷的 **{sum(p[4] for p in PAPERS)}** 題。其中 **{sum(r[0]>1 for r in rows)}** 個詞收錄於兩題以上，**{sum(r[1]>1 for r in rows)}** 個詞跨卷出現。", "",
        "依重複次數由高到低排列。找特定單字可使用頁面搜尋，查題號請點下方分卷連結。", "",
        "- **收錄題數** 合併原卷和筆記的題號。同一題出現多次、同時收在兩處或重做都只計一次。每題共用的條件歸入各適用題號。",
        "- **重複次數** 扣掉第一次。例如收錄在 3 題，重複 2 次。無題號的通用讀題保留於分卷，不增加題數或卷數。",
        "- **原卷題數** 只統計能從試題文字辨識的題號，含題幹、選項及可讀的程式碼。筆記補充另列。掃描、斷字與圖中用字可能漏計。",
        "- 忽略大小寫和多餘空格，按完整詞或片語比對。單複數、動詞變化及連字號不同的拼法分開統計。數字只反映目前收錄範圍。", "",
        "## 分卷查題號", "", "|簡稱|試卷|範圍|題數|詞條|", "|---|---|---|---:|---:|", *index, "",
        "## 單字與片語", "", "|英文|中文|收錄題數|重複次數|涵蓋卷數|原卷題數|來源卷|", "|---|---|---:|---:|---:|---:|---|",
    ]
    outputs[ROOT / "VOCABULARY.md"] = "\n".join(header + [r[-1] for r in rows])+"\n"
    return outputs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="只檢查差異，不寫入")
    args = parser.parse_args()
    for path, content in build().items():
        if args.check:
            if path.read_text(encoding="utf-8") != content:
                raise SystemExit(f"未同步 {path}")
        else:
            path.write_text(content, encoding="utf-8")
