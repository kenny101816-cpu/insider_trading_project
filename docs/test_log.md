# 測試紀錄

| 編號 | 輸入與預期值（含容差） | 實際結果 | 通過或失敗 | 處理 |
|---|---|---|---|---|
| T01 | 輸入：SEC Insider Transactions 2024Q1。預期：合併申報表前後筆數一致（容差 0 筆） | 共 111,404 筆交易，代碼 P 有 5,954 筆；合併前後筆數一致 | 通過 | 無需處理（在舊資料夾的筆記本執行，新專案的程式寫好後要重跑） |
| T02 | 2024q1 代碼 P 筆數；預期 5,954（11/26 在 MacBook 舊筆記本獨立計算），容差 0 | 5,954 | 通過 | — |
| T03 | 40 季每季合併申報表前後筆數；預期相同（validate="many_to_one" 加 assert） | 40 季皆相同，無報錯 | 通過 | — |
| T04 | 事件表以 CIK × 交易日檢查重複；預期 0 | 0 | 通過 | — |
| T05 | 各事件交易筆數加總 vs 合併前交易數；預期相等（306,916） | True | 通過 | — |
| T06 | 第一個事件的 CAR5，迴圈 np.polyfit vs statsmodels OLS 獨立重算；容差 1e-10 | 0.0847190751212124 vs 0.0847190751212124 | 通過 | — |
| T07 | 縮尾後 CAR 是否都在原始 1%–99% 百分位之間；預期 True | True | 通過 | — |
| T08 | 每年大型股比例；預期約 0.5 | 2015–2024 每年皆 0.5 | 通過 | — |
| T09 | 日曆時間投資組合 alpha 與 NW t 值，R（sandwich, lag 8）vs Python（statsmodels HAC, maxlags 8）；容差 1e-8 | alpha 差 4.0e-16，t 值差 6.0e-12（修正 D05 後） | 通過 | D05 |
| T10 | 截面 t 檢定 9 組平均 CAR 與 t 值，R t.test vs Python scipy；容差 1e-8 | 平均差 3.5e-18，t 值差 7.1e-15 | 通過 | — |
| T11 | bootstrap 可重現性：種子 20261212、B = 1000，同一程式執行兩次；預期結果完全相同 | 兩次 CAR60 信賴區間完全相同 | 通過 | — |
| T12 | 申報日起點不得早於交易日起點；預期 0 個衝突 | 第一次 3 個衝突 | 失敗 → 查明原因後修正規則（見 D06） | D06 |
| T13 | merge-check 正常案例：2024Q1 NONDERIV_TRANS × SUBMISSION，鍵 ACCESSION_NUMBER；預期合併後列數 = 左表列數 111,404（容差 0），無 FAIL | 合併前後皆 111,404 列，結果 WARN（658 列代號為 N/A、NA 等像缺值的文字），結束碼 0 | 通過 | 代號 WARN 待決定處理方式；報告 outputs/skill_runs/20261212_212214_merge_check.md |
| T14 | merge-check 異常案例：tests/fixtures/trans_bad.csv × sub_bad.csv（右表 A2 重複）；預期回報 FAIL、列出 A2、結束碼 1 | FAIL，列出 A2（1 個鍵、2 列），結束碼 1；另有 WARN（2 列代號 NA） | 通過 | 發現限制：FAIL 後就停止，左表 A3 對不到右表未被回報；已註明於 SKILL.md「已知限制」；報告 outputs/skill_runs/20261212_212334_merge_check.md |
| T15 | 06_figures.ipynb：圖 1 第 60 天累積值 vs 事件表 CAR60；容差 1e-8 | 最大差距 1.4e-12 | 通過 | — |
| T16 | 圖 1 第 60 天縮尾後平均 vs 表 4 平均 CAR60（0.0343） | 0.0343 | 通過 | — |