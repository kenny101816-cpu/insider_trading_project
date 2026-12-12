# CLAUDE.md：內部人買進超額報酬專題

這份檔案是給 Claude Code 的專案說明。每次開始工作前請先讀完。

## 專題背景

- 課程：國立政治大學統計學系「程式設計與統計軟體」（115-1），期末分組專題
- 組員：2 人，但份量以一般 6 人組的標準規劃
- 老師的指引：`docs/guidelines.pdf`（指引 v1.1）。所有產出都要符合它的要求
- 最後期限：12/18 團體成果定稿；12/19–12/22 互評；12/27 個人反思

## 研究題目

美股內部人公開市場買進後，是否有超額報酬？大型股與小型股的比較（2015–2024）

## 研究設計（已決定，要改動必須先問我）

- 事件：SEC Form 4 交易代碼 P（公開市場買進）；只用原始 Form 4（DOCUMENT_TYPE == "4"），排除修正申報 4/A
- 事件單位：同一家公司（股票代號）、同一個交易日的所有買進合併成一個事件
- 主分析以交易日為事件日；延伸分析改用申報日
- 超額報酬：市場模型，估計窗為事件前第 250 到第 30 個交易日；計算事件後 5、20、60 日 CAR
- 穩健性：Fama-French 三因子
- 依事件前市值分大型股、小型股，各自檢定並檢定兩組差異
- 統計：截面 t 檢定、bootstrap 信賴區間、日曆時間投資組合 + Newey-West
- 資料來源：SEC Insider Transactions Data Sets（每季 zip）、Yahoo Finance（yfinance）、Kenneth French Data Library
- 分工：Python 負責下載、清理、計算 CAR、畫圖；R 用 sandwich 套件做 Newey-West 與 bootstrap，並獨立重算 Python 的主要數字
- 已知風險：yfinance 可能抓不到已下市股票，會造成存活者偏誤；要記錄抓不到的比例，寫進研究限制

## 工作規則（一定要遵守）

1. 一律用繁體中文回答。
2. 我的 Python 是基礎程度，看得懂也會修改，但還不熟練從零寫。**每次只做一小步**，不要一次寫完整支程式。
3. 每段新程式都要**逐行解釋**在做什麼。老師會個別追問，我必須講得出來。
4. 修改或新增檔案之前，先列出計畫（要改哪些檔案、為什麼），等我同意再動手。
5. 統計方法要說明：在檢定什麼、假設是什麼、什麼情況下會失效。推導要一步一步寫，證明前先說要證明什麼。
6. 每一段講解最後附「重點回顧」。
7. 不要自己宣稱「測試通過」。測試的預期值要來自定義、理論或獨立計算，並實際執行後才算數。
8. 刪除檔案、安裝套件、需要網路的操作、任何花錢的操作，都要先問我。

## 過程證據（老師評分會看，必須真實）

- 每次有決定、錯誤、修正或測試結果，就在 `docs/process_log.md` 新增一列：日期｜階段（Define / Plan / Review / Code / Test / Reflect）｜發生什麼｜人工決策
- 只記真的發生過的事，**絕對不能捏造**錯誤或過程。指引明文禁止
- 測試結果記在 `docs/test_log.md`，格式：編號（T01、T02…）｜輸入與預期值（含容差）｜實際結果｜通過或失敗｜處理
- 除錯記在 `docs/debug_log.md`：編號｜重現輸入｜預期與實際｜原因｜AI 建議｜人工判斷｜修正後重測結果

## 資料夾結構

```
insider_trading_project/
├── CLAUDE.md
├── README.md
├── .gitignore
├── .env              ← 不上傳，放 SEC_USER_AGENT
├── .env.example      ← 上傳，只有欄位名稱沒有內容
├── requirements.txt
├── data/
│   ├── raw/          ← 原始下載檔，唯讀，不上傳
│   └── processed/    ← 程式產生的清理後資料
├── src/              ← Python 程式
├── R/                ← R 程式
├── notebooks/        ← 探索用的筆記本
├── tests/            ← 測試
├── outputs/          ← 圖表與結果表
├── docs/             ← 提案、資料字典、過程紀錄、測試紀錄、AI 揭露
└── .claude/skills/   ← AI skill（SKILL.md）
```

- 一律用相對路徑讀寫檔案
- 原始資料只讀不改，所有清理都用程式重跑
- 亂數要設定種子並記錄
- SEC 下載需要 User-Agent（英文名 + email），從 `.env` 讀取，不要寫死在程式裡

## Git 規則

- 每完成一個小步驟就 commit，訊息用中文寫清楚做了什麼
- 絕對不要用 `git push --force`、`git reset --hard`、`git clean`
- 遇到衝突或錯誤就停下來問我
- commit 前檢查沒有把 `.env`、`data/raw/`、`.venv/`、`.DS_Store` 加進去

## 快捷指令

- 我說「開工」：先 `git pull`，再讀 `docs/process_log.md` 最後幾筆，用三句話告訴我目前進度和下一步
- 我說「收工」：更新本檔案的「目前進度」、檢查 git status 有沒有不該上傳的檔案、然後 add / commit / push

## 目前進度

- 2026-11-26：提案已完成（`docs/proposal.md`）；交給老師與否待更新
- 2026-12-12：改用 ASUS Windows 電腦（專案在 claude-projects，.venv 為 Python 3.12.10）
- 2026-12-12：主流程已在 notebooks/01–04 完成：下載 40 季 → 152,380 個事件 → 股價覆蓋率 59.5% → 77,834 個事件算出 CAR；截面 t 檢定、日曆時間 FF3 + Newey-West、R 交叉檢核與 bootstrap、申報日延伸分析都做完（T01–T12；除錯到 D06）
- 2026-12-12：新增 merge-check skill（`.claude/skills/merge-check/`），正常與異常案例驗證 T13、T14 通過；已知限制：FAIL 後不再回報找不到對應的鍵（已寫進 SKILL.md）
- 待決定：2024Q1 申報表有 658 列代號是 N/A、NA、NAN、NONE、None 等文字。01_download 與 02_events 用 `read_csv(dtype=str)` 預設讀檔，這些代號可能已被當成缺值，並在「有代號」篩選時被排除；影響多少個事件還沒算
- 下一步：(1) 算出上述代號誤判影響的事件數，決定要不要加 `keep_default_na=False` 重跑；(2) 研究報告、圖表與 README；12/18 團體成果定稿
