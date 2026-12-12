"""事件資料合併檢查：檢查鍵值、重複、列數與代號誤判，發現嚴重問題就回報並停止。"""
import argparse, sys, zipfile
from datetime import datetime
from pathlib import Path
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
NA_LIKE = {"NA", "N/A", "NULL", "NAN", "NONE", "#N/A", "<NA>"}


def read(path, sep):
    if "::" in path:
        zpath, member = path.split("::")
        with zipfile.ZipFile(zpath) as z:
            return pd.read_csv(z.open(member), sep=sep, dtype=str, keep_default_na=False)
    return pd.read_csv(path, sep=sep, dtype=str, keep_default_na=False)


def finish(a, lines, status):
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    text = "\n".join([f"# 合併檢查報告 {stamp}", "", f"- 左表：{a.left}", f"- 右表：{a.right}",
                      f"- 鍵：{a.on}", f"- 結果：**{status}**", "", "| 等級 | 內容 |", "| --- | --- |"] + lines)
    path = out / f"{stamp}_merge_check.md"
    path.write_text(text, encoding="utf-8")
    print(text)
    print(f"\n報告已存：{path}")
    sys.exit(1 if status == "FAIL" else 0)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--left", required=True)
    p.add_argument("--right", required=True)
    p.add_argument("--on", required=True)
    p.add_argument("--sep", default=",")
    p.add_argument("--ticker-col", default=None)
    p.add_argument("--out", default="outputs/skill_runs")
    a = p.parse_args()
    sep = "\t" if a.sep == "tab" else a.sep
    lines, state = [], {"status": "PASS"}

    def log(level, msg):
        if level == "FAIL":
            state["status"] = "FAIL"
        elif level == "WARN" and state["status"] == "PASS":
            state["status"] = "WARN"
        lines.append(f"| {level} | {msg} |")

    left, right = read(a.left, sep), read(a.right, sep)
    log("INFO", f"左表 {len(left):,} 列；右表 {len(right):,} 列；鍵 {a.on}")

    for name, df in [("左表", left), ("右表", right)]:
        if a.on not in df.columns:
            log("FAIL", f"{name}沒有鍵欄位 {a.on}，停止")
    if state["status"] == "FAIL":
        finish(a, lines, "FAIL")

    for name, df in [("左表", left), ("右表", right)]:
        n_empty = int((df[a.on].str.strip() == "").sum())
        if n_empty:
            log("WARN", f"{name}鍵值空白 {n_empty} 列")

    if a.ticker_col:
        for name, df in [("左表", left), ("右表", right)]:
            if a.ticker_col in df.columns:
                bad = df[a.ticker_col].str.strip().str.upper().isin(NA_LIKE)
                if bad.any():
                    ex = sorted(df.loc[bad, a.ticker_col].unique())[:5]
                    log("WARN", f"{name} {a.ticker_col} 有 {int(bad.sum())} 列像缺值的文字 {ex}，用 pandas 預設讀檔會被誤判成 NaN")

    dup = right[right[a.on].duplicated(keep=False)]
    if len(dup):
        log("FAIL", f"右表鍵值重複 {dup[a.on].nunique()} 個（{len(dup)} 列），例：{dup[a.on].unique()[:5].tolist()}；合併後列數會膨脹，停止")
        finish(a, lines, "FAIL")

    m = left.merge(right, on=a.on, how="left", indicator=True)
    log("INFO", f"合併後 {len(m):,} 列（合併前左表 {len(left):,} 列）")
    if len(m) != len(left):
        log("FAIL", "合併後列數改變")
    nomatch = int((m["_merge"] == "left_only").sum())
    if nomatch:
        log("WARN", f"左表有 {nomatch} 列在右表找不到對應（{nomatch / len(left):.2%}）")
    finish(a, lines, state["status"])


if __name__ == "__main__":
    main()