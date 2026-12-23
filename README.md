# 美股內部人公開市場買進後的超額報酬：大型股與小型股比較（2015–2024）

程式設計與統計軟體（115-1）期末專題

## 問題與範圍

美國公司內部人（董事、高階主管）以自有資金在公開市場買進自家股票後，股價是否出現超額報酬？大型股與小型股是否不同？投資人在申報公開後才跟單，是否仍有超額報酬？

- 樣本：SEC Form 4 代碼 P（公開市場買進），交易日 2015-01-01 至 2024-12-31
- 方法：市場模型事件研究（CAR5、CAR20、CAR60）、日曆時間投資組合（CAPM、Fama-French 三因子，Newey-West 標準誤）、bootstrap 信賴區間
- 主要結果：CAR60 平均 3.43%；日曆時間 FF3 年化 alpha 9.2%（t = 5.31）；申報日跟單年化 alpha 7.9%（t = 4.37）

## 成員與責任

| 成員 | 負責 |
| --- | --- |
| 劉宥寬 | 資料下載與清理、CAR 與日曆時間分析、R 交叉檢核、merge-check skill、書面報告、成果網站 |
| 徐驊諺 | 簡報製作、影片製作、獨立重跑與結果驗證 |

## 示範入口

- 主要結果表：`outputs/car_main.csv`、`outputs/calendar_alpha_python.csv`、`outputs/bootstrap_car60.csv`、`outputs/filing_car.csv`
- 圖表：`outputs/fig1_car_path.png`、`outputs/fig2_coverage.png`
- 成果網站：`index.htm`

## 資料來源與授權

| 資料 | 來源 | 下載日 | 授權與再散布 |
| --- | --- | --- | --- |
| SEC Insider Transactions Data Sets，2015q1–2024q4 | https://www.sec.gov/files/structureddata/data/insider-transactions-data-sets/ | 2026-12-12 | 美國政府公開資料。repo 不附原始檔，只附下載程式與雜湊值 |
| Yahoo Finance 日股價（yfinance 1.8.0） | https://pypi.org/project/yfinance/ | 2026-12-12 | 依 Yahoo 使用條款不再散布，只附下載程式 |
| Fama-French 三因子日資料 | https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html | 2026-12-12 | 學術免費使用 |

原始檔的 SHA-256 記錄在 `docs/data_snapshot.csv`；French 檔案 SHA-256 為 `22ddbe90cb8a14084074524f6c5c2b7d64f79ae31c7575143cefc0e68e0199fa`。

## 環境

| 項目 | 版本 |
| --- | --- |
| 作業系統 | Windows 11（主要執行）、macOS（環境建置時測試） |
| Python | 3.12.10（macOS 上以 3.13.5 測試過） |
| 主要 Python 套件 | pandas 3.1.1、statsmodels 0.15.0、yfinance 1.8.0、scipy 1.18.1、matplotlib 3.11.2；完整版本見 `requirements.txt` |
| R | 4.6.1 |
| R 套件 | sandwich 3.1-3、lmtest 0.9-40；版本鎖定於 `renv.lock`，執行環境見 `docs/r_sessioninfo.txt` |

## 安裝

所有指令都在專案根目錄執行。

1. 建立 Python 虛擬環境並安裝套件：
   ```
   python -m venv .venv
   .venv\Scripts\python -m pip install -r requirements.txt
   ```
   macOS 把 `.venv\Scripts\python` 換成 `.venv/bin/python`。
2. 安裝 R 套件：
   ```
   Rscript -e "install.packages('renv', repos='https://cloud.r-project.org'); renv::restore()"
   ```
   Windows 若找不到 `Rscript`，改用完整路徑，例如 `& "C:\Program Files\R\R-4.6.1\bin\Rscript.exe"`。
3. 複製 `.env.example` 為 `.env`，填入 SEC 要求的身分（只能用英文）：
   ```
   SEC_USER_AGENT=Your Name your@email.com
   ```
   `.env` 已列入 `.gitignore`，不會上傳。

## 最小示例（約 5 分鐘）

不需要下載全部資料，用來確認環境與程式正確。

| 步驟 | 指令 | 輸入 | 預期輸出 | 容差 | 時間 |
| --- | --- | --- | --- | --- | --- |
| Python | `.venv\Scripts\python src/minimal_example.py` | 線上下載 SEC 2024q1（需網路） | 交易 111,404 筆、代碼 P 5,954 筆、合併後 5,954 筆 | 0 | 1–2 分鐘 |
| R | `Rscript R/00_minimal_alpha.R` | repo 內的 `outputs/calendar_portfolio.csv`（不需網路） | 全部組合 FF3 日 alpha 0.0003636、t 值 5.3088 | t 值 ±0.001 | 數秒 |

兩個都印出「通過」即完成。

## 完整重跑

依序執行，每支筆記本以 `.venv` 為 kernel：

| 順序 | 程式 | 需要網路 | 大致時間 | 主要輸出 |
| --- | --- | --- | --- | --- |
| 1 | `notebooks/01_download.ipynb` | 是（SEC） | 5–10 分鐘 | `data/processed/buys_raw.csv`、`docs/data_snapshot.csv` |
| 2 | `notebooks/02_events.ipynb` | 否 | 1 分鐘 | `data/processed/events.csv`、`outputs/sample_selection.csv` |
| 3 | `notebooks/03_prices.ipynb` | 是（Yahoo） | 約 4 小時 | `data/processed/prices.csv`、`events_priced.csv` |
| 4 | `notebooks/04_car.ipynb` | 是（French） | 3–5 分鐘 | `outputs/car_main.csv` 等結果表 |
| 5 | `Rscript R/01_crosscheck.R` | 否 | 1–2 分鐘 | `outputs/calendar_alpha_r.csv`、`outputs/bootstrap_car60.csv` |
| 6 | `notebooks/05_check_na.ipynb` | 否 | 1 分鐘 | 代號誤判影響事件數 |
| 7 | `notebooks/06_figures.ipynb` | 否 | 2 分鐘 | `outputs/fig1_car_path.png`、`outputs/fig2_coverage.png` |

- 路徑一律為相對路徑；原始資料存於 `data/raw/`，只讀不改，`data/processed/` 由程式重新產生。
- 亂數：bootstrap 種子 20261212，重抽 1,000 次（`R/01_crosscheck.R`）。
- 離線備援：第 3 步無法連線時，可改用 `R/00_minimal_alpha.R` 以 repo 內的 `outputs/calendar_portfolio.csv` 重現主要 alpha。

## 測試

- 測試紀錄：`docs/test_log.md`（T01–T16）；除錯紀錄：`docs/debug_log.md`（D01–D06）；決策過程：`docs/process_log.md`
- AI skill：`.claude/skills/merge-check/`，在 Claude Code 中說「用 merge-check 檢查…」即可使用；異常案例測試資料在 `tests/fixtures/`
- AI 使用揭露：`docs/ai_disclosure.md`

## 已知問題

- Yahoo Finance 會限速，第 3 步已設定逐檔下載、每批間隔 20 秒，所以耗時長。
- Yahoo 沒有已下市股票的資料，只有 59.5% 的事件取得股價（存活者偏誤，見報告第 7 節）。
- Yahoo 的調整後股價可能隨時間更新，重跑結果的小數位可能與報告略有差異。
- 讀檔需加 `keep_default_na=False`，否則 `NA` 等股票代號會被當成缺值。

## 獨立重跑紀錄

由非主要作者在全新資料夾依本 README 執行。

| 測試者 | 日期 | 環境 | 版本（commit） | 指令 | 結果 | 修正 |
| --- | --- | --- | --- | --- | --- | --- |
| 徐驊諺 | 2026-12-16 | Windows 11 家用版 (10.0.26300)；Python 3.13.2；R 4.5.1；Rtools45 | `f0f931183c2aae3303e379b2eb175be59174748c` | `.\.venv\Scripts\python.exe src/minimal_example.py`；`& "C:\Program Files\R\R-4.5.1\bin\Rscript.exe" R/00_minimal_alpha.R` | Python 通過：交易 111404 筆、代碼 P 5954 筆、合併後 5954 筆；R 通過：日 alpha = 0.0003635839，t = 5.308821 | 初次 GitHub 授權未完成，重新 clone 成功；虛擬環境建立位置錯誤，改至專案根目錄；Rscript 無法辨識，改用完整路徑；R 套件還原失敗（make not found），安裝 Rtools45 後重新執行 renv::restore(prompt=FALSE)，確認套件庫已同步。R 版本與 lockfile 不同，部分套件有編譯版本警告及未使用套件警告，但兩項最小示例均通過。使用 ChatGPT 協助指令說明及除錯，由徐驊諺實際操作與驗證。 |

## 版本

最終版本標籤：`final-v1.0`（指向含本 README 的定稿 commit；以 `git checkout final-v1.0` 取得，對應的 SHA 可用 `git rev-list -n 1 final-v1.0` 查詢）
