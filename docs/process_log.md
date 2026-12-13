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
| 2026-12-12 | Review | 決定只留 Form 4，排除 4/A（更正版，會重複計算）、Form 5 與 5/A（年度補報，申報日可能晚數月，會扭曲申報日延伸分析） | 同意，只留 Form 4 |
| 2026-12-12 | Code | notebooks/02_events.ipynb：轉換日期與數字，依期間、股數價格 > 0、有代號、申報日不早於交易日篩選，306,916 筆交易合併成 152,380 個「公司 CIK × 交易日」事件；篩選表存 outputs/sample_selection.csv | 用 CIK 分組（永久編號，代號會變）；申報日取同日最早一份 |
| 2026-12-12 | Review | 申報延遲中位數 2 天、11.5% 超過 4 天、最大 3,627 天 | 主分析用交易日不受影響；極端晚報留待申報日延伸分析再處理 |
| 2026-12-12 | Test | 03_prices.ipynb 開始用 yfinance 分 42 批下載股價；第 1 批 200 檔僅 86 檔有資料（約 43%），失敗多為已下市，另有髒代號如 "OSH"、(NLNK)、(NYSE:FBC) | 繼續下載；全部完成後計算覆蓋率、清理代號補抓，並比較有無資料事件的差異以評估存活者偏誤 |
| 2026-12-12 | Code | 03_prices.ipynb 改為 threads=False、每批間隔 20 秒後重跑，42 批於 17:28 完成（第 9–42 批約 3.5 小時） | 以時間換取穩定，避免再被限速 |
| 2026-12-12 | Code | 03_prices.ipynb 補抓第 9 批與清理後的髒代號（3 批 retry 檔），合併後 4,216 個代號有股價；事件覆蓋率 57.4% → 59.5%；存 events_priced.csv、prices.csv | 分析樣本限定為有股價的事件 |
| 2026-12-12 | Review | 存活者偏誤：各年事件覆蓋率由 2015 年 45.4% 升至 2024 年 80.0%；有無股價事件的買進金額中位數相近（38,658 vs 36,850 美元），申報延遲中位數 2 天 vs 1 天 | 寫入研究限制；偏誤方向不確定（下市可能因破產或被併購） |
| 2026-12-12 | Code | 04_car.ipynb：下載 French 三因子（第 3 個資料來源）；市場模型估計期 [−250, −31]、至少 120 天，事件期從 +1 起算 CAR5/20/60；81,901 個事件算出 CAR | 事件期從 +1 天開始（第 0 天為內部人自己的買進日） |
| 2026-12-12 | Review | CAR 有極端值（CAR60 最小 −3,594），為雞蛋水餃股的資料錯誤；無法取得歷史市值 | 排除事件日股價 < 1 美元、CAR 做 1%/99% 縮尾；改以估計期平均每日成交金額（DVOL）代理公司規模，每年依中位數分大小型 |
| 2026-12-12 | Test | 77,834 個事件：平均 CAR5/20/60 = 1.38%/1.90%/3.43%，截面 t 檢定皆顯著；小型股 CAR60 反而比大型股低 0.53 個百分點（Welch p = 0.007） | 照實報告，與文獻預期相反之處列入討論 |
| 2026-12-12 | Code | 04_car.ipynb 建日曆時間投資組合（持有 60 天、同日同股只算一次、日報酬 0.1%/99.9% 縮尾、每日至少 10 檔），CAPM 與 FF3 迴歸、Newey-West lag 8 | lag 依經驗公式 4(T/100)^(2/9) ≈ 8 |
| 2026-12-12 | Test | FF3 年化 alpha：全部 9.2%（t = 5.31）、大型 6.6%（t = 3.89）、小型 12.6%（t = 5.21）；CAPM 下全部組合不顯著（p = 0.057）；SMB、HML 係數皆為正 | 處理事件聚集後小型股 alpha 較大，與截面結果相反，兩者並列報告 |
| 2026-12-12 | Code | R/01_crosscheck.R：R 獨立重算日曆時間 alpha 與截面 t 檢定，並做 CAR60 bootstrap 95% 信賴區間（種子 20261212、B = 1000） | — |
| 2026-12-12 | Code | 04_car.ipynb 延伸分析：改以申報日隔天為起點計算 CAR，並建立申報日跟單的日曆時間投資組合 | 申報可能在收盤後公開，所以從隔天起算 |
| 2026-12-12 | Test | 申報日 CAR5/20/60 = 1.10%/1.66%/3.14%（交易日為 1.38%/1.90%/3.43%）皆顯著；跟單策略 FF3 年化 alpha 7.87%（t = 4.37），交易日起算為 9.16%；晚報組申報日 CAR 反而較高 | 結論：散戶看申報再跟單仍有超額報酬，約少 1.3 個百分點；未扣交易成本列入限制；晚報組現象僅作觀察 |
| 2026-12-12 | Review | 用 merge-check skill 檢查 2024Q1 NONDERIV_TRANS × SUBMISSION（鍵 ACCESSION_NUMBER）：右表鍵值唯一，合併前後皆 111,404 列；WARN：SUBMISSION 的 ISSUERTRADINGSYMBOL 有 658 列為 N/A、NA、NAN、NONE、None 等文字，pandas 預設讀檔會誤判成 NaN（報告：outputs/skill_runs/20261212_212214_merge_check.md） | 合併本身可行；代號誤判問題尚待決定處理方式（考慮讀檔加 keep_default_na=False，再查這 658 列是否為真實代號） |
| 2026-12-12 | Test | merge-check 驗證：正常案例 2024Q1 合併後 111,404 列（T13 通過）；異常案例 tests/fixtures 右表 A2 重複，回報 FAIL 並以結束碼 1 停止（T14 通過）；發現 FAIL 後腳本不再檢查找不到對應的鍵（左表 A3 未被回報） | 不修改腳本，先在 SKILL.md 新增「已知限制」註明；修掉 FAIL 後須重跑才能看到完整檢查結果 |
| 2026-12-13 | Review | 05_check_na.ipynb：以 keep_default_na=False 重讀 40 季，量化代號被誤判為缺值的影響：共 2,870 個事件，其中 NONE 2,089、N/A 715 為非上市公司（排除正確），NA 101、NAN 12 可能為真實代號（最多 113 個事件，占 0.07%） | 影響可忽略，不重跑主流程，列入研究限制 |
| 2026-12-13 | Code | 06_figures.ipynb：產生圖 1（大小型股平均 CAR 路徑，95% 信賴區間）與圖 2（各年股價覆蓋率），存 outputs/fig1_car_path.png、fig2_coverage.png | 圖表標註編號、變數、單位、樣本數、期間與來源 |
| 2026-12-13 | Review | 報告草稿：參考文獻卷期頁碼逐篇對照 RePEc/NBER 書目資料；正文約 10 頁（A4），符合 8–12 頁 | AI 初稿的文獻資訊憑記憶撰寫，經查證後才定稿 |
| 2026-12-13 | Code | 新增 README、最小示例（Python、R）、AI 使用揭露、renv.lock 與 r_sessioninfo.txt，兩個最小示例皆通過 | — |
| 2026-12-13 | Review | 新增 docs/data_dictionary.md（SEC 原始欄位、events_final、prices、ff3_daily、outputs 11 個 csv），依程式碼撰寫欄位說明並唯讀統計列數與缺值；發現 filing_car.csv、calendar_portfolio_filing.csv 的產生程式不在 repo，05_check_na、06_figures 筆記本為 0 位元組，prices.csv 有 4,863 列收盤價 ≤ 0，皆標為待確認 | 筆記本未存檔已補存；異常股價影響可忽略，列入報告資料品質與研究限制，不重跑 |