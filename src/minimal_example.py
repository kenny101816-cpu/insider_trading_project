"""最小示例（Python）：只下載 SEC 2024q1，檢查交易與代碼 P 筆數。約 1–2 分鐘。"""
import io
import os
import sys
import zipfile

import pandas as pd
import requests
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding="utf-8")
load_dotenv()
ua = os.getenv("SEC_USER_AGENT")
if not ua:
    sys.exit("請先在 .env 設定 SEC_USER_AGENT（英文姓名＋email）")

url = "https://www.sec.gov/files/structureddata/data/insider-transactions-data-sets/2024q1_form345.zip"
r = requests.get(url, headers={"User-Agent": ua}, timeout=120)
r.raise_for_status()
z = zipfile.ZipFile(io.BytesIO(r.content))
sub = pd.read_csv(z.open("SUBMISSION.tsv"), sep="\t", dtype=str, keep_default_na=False)
trans = pd.read_csv(z.open("NONDERIV_TRANS.tsv"), sep="\t", dtype=str, keep_default_na=False)

buys = trans[trans["TRANS_CODE"] == "P"]
merged = buys.merge(sub[["ACCESSION_NUMBER", "ISSUERTRADINGSYMBOL"]], on="ACCESSION_NUMBER", how="left")

print("交易筆數：", len(trans), "（預期 111404）")
print("代碼 P 筆數：", len(buys), "（預期 5954）")
print("合併後筆數：", len(merged), "（預期與代碼 P 筆數相同）")
ok = len(trans) == 111404 and len(buys) == 5954 and len(merged) == len(buys)
print("結果：", "通過" if ok else "未通過")
