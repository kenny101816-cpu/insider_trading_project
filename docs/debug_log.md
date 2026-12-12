# 除錯紀錄

| 編號 | 重現輸入 | 預期與實際 | 原因 | AI 建議 | 人工判斷 | 修正後重測結果 |
|---|---|---|---|---|---|---|
| #1 | headers 的欄位名稱 `User-Agent` 被改成中文名字 | 預期：正常送出請求；實際：UnicodeEncodeError | HTTP 標頭只接受 ASCII，欄位名稱必須是 `User-Agent` | 未記錄 | 未記錄 | 未記錄 |
| D02 | 03_prices.ipynb 讀 events.csv 後執行 sorted(代號) | 預期得到代號清單；實際 TypeError: '<' not supported between 'float' and 'str' | read_csv 預設把 NA、NULL 等文字當缺失值，股票代號被轉成 NaN | 讀檔加 keep_default_na=False，TICKER 指定為字串 | 採用；並註記第 1、2 步讀檔可能有同樣問題，待確認影響筆數 | 重跑後代號清單正常產生 |
| D03 | 03_prices.ipynb 下載第 9 批之後 | 預期該批存檔；實際 KeyError: ['Date'] | Yahoo 限速（YFRateLimitError），整批 200 檔皆失敗，回傳空表格，沒有 Date 欄 | 空表格就跳過不存檔並休息 120 秒；改 threads=False、每批間隔 20 秒；index 名稱固定為 Date | 採用；限速期間漏抓的股票，全部跑完後再補抓一輪 | 重跑後 42 批完成，未再出現 KeyError |
| D04 | 03_prices.ipynb 覆蓋率檢查 | 預期各批覆蓋率相近（約 45–57%）；實際第 9 批為 0% | 第 9 批在限速時下載，Yahoo 回傳的表格不是空的但全為缺值，dropna 後存成空檔，所以被當成已完成而跳過 | 不刪原檔，另存 retry_ 檔補抓第 9 批與清理後的髒代號；清理對照表存 ticker_clean_map.csv | 採用 | 補抓 3 批，事件覆蓋率 57.4% → 59.5% |
| D05 | R/01_crosscheck.R 重算日曆時間 FF3 alpha 的 Newey-West t 值 | 預期與 Python 一致；實際 alpha 一致（差 4e-16），t 值差 0.004 | R 設 adjust = TRUE 做了 n/(n−k) 小樣本修正，statsmodels HAC 預設未修正；差距比值 1.000778 = √(2574/2570) | 改為 adjust = FALSE | 採用；原先「statsmodels 預設會修正」為 AI 判斷錯誤，經比值驗算確認 | 重跑後 t 值最大差距 6.0e-12 |
| D06 | 04_car.ipynb 申報日 CAR，T12 檢查申報日起點是否早於交易日起點 | 預期 0 個；實際 3 個 | 2 個交易日為耶穌受難日休市（DSS 2018-03-30、RNST 2023-04-07），當日申報，兩起點同落下一交易日；1 個為資料缺口（SING 2023-12-19 至 12-21 無股價） | AI 原先推測為週末或假日，建議印出星期幾驗證 | 驗證後 2 個為假日、1 個為資料缺口，與原推測不完全相同；規則改為申報日起點不得早於交易日起點 | 重跑後跟單策略 FF3 年化 alpha 仍為 7.87%（t = 4.37） |