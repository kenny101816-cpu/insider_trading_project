# 過程紀錄

| 日期 | 階段 | 發生什麼 | 人工決策 |
|---|---|---|---|
| 2026-11-12 | Define | 討論三個候選題（題目細節：未記錄） | 暫定加密貨幣題 |
| 2026-11-26 | Define | 決定換題，在 AI 引導下比較研究方向 | 選定美股內部人買進（Form 4），主問題是買進後有沒有超額報酬，大小型股分開比較，期間 2015–2024 |
| 2026-11-26 | Plan | AI 建議以交易日為主分析、申報日為延伸分析 | 接受 |
| 2026-11-26 | Plan | AI 指出下市股造成的存活者偏誤是最大風險 | 接受，寫進研究限制，並記錄 yfinance 抓不到的比例 |
| 2026-11-26 | Plan | 討論事件定義 | 事件單位是「公司 × 交易日」，只用原始 Form 4，排除 4/A |
| 2026-11-26 | Test | 在舊資料夾的筆記本用 2024Q1 執行 T01 | 通過，見 test_log.md |
| 2026-11-26 | Code | 除錯 #1：headers 欄位名稱改成中文名字，出現 UnicodeEncodeError | 已修正，見 debug_log.md |
| 2026-11-26 | Plan | 建立新專案資料夾結構、.gitignore、.env.example、紀錄檔、README 空殼 | 同意 .gitignore 用 `data/raw/*` 加 `!data/raw/.gitkeep`；requirements.txt 延到裝套件時再產生 |
| 2026-11-26 | Plan | 用 Python 3.13.5 建立 .venv，安裝 pandas 3.1.1、requests 2.34.2、python-dotenv 1.2.4、yfinance 1.8.0、statsmodels 0.15.0、matplotlib 3.11.2、ipykernel 7.4.0；pip freeze 產生 requirements.txt（63 行）；git init | requirements 用 pip freeze 鎖定全部套件版本；commit 加 Co-Authored-By 作為 AI 揭露證據 |
| 2026-11-26 | Plan | AI 提醒 docs/guidelines.pdf 會被 commit，若 repo 公開等於公開老師的指引 | 選擇只留本機：加進 .gitignore、用 git rm --cached 移出暫存區；README 註明指引請向授課教師取得 |
| 2026-12-12 | Plan | 改用 ASUS Windows 電腦，從 GitHub clone 專案到 claude-projects（避開 OneDrive 同步），重建 .venv（Python 3.12.10，MacBook 為 3.13.5），requirements.txt 安裝成功 | 決定用這台電腦繼續做 |
| 2026-12-12 | Code | notebooks/01_download.ipynb：下載 2015q1–2024q4 共 40 季 SEC Form 3/4/5 資料，SHA-256 記入 docs/data_snapshot.csv；挑出代碼 P 共 338,781 筆，存成 data/processed/buys_raw.csv | — |
| 2026-12-12 | Review | 發現文件類型除 4、4/A 外還有 Form 5（6,776 筆）與 5/A（195 筆）；Form 5 為年度補報，申報日可能晚數月 | 待決定 |