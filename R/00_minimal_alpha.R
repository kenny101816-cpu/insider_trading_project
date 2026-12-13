# 最小示例（R）：用 repo 內的 outputs/calendar_portfolio.csv 重算全部組合的 FF3 alpha，不需網路
library(sandwich)
library(lmtest)

port <- read.csv("outputs/calendar_portfolio.csv")
port$Y <- port$ALL - port$RF
fit <- lm(Y ~ MKTRF + SMB + HML, data = port)
ct <- coeftest(fit, vcov = NeweyWest(fit, lag = 8, prewhite = FALSE, adjust = FALSE))

cat("日 alpha =", ct[1, 1], "（預期 0.0003636）\n")
cat("t 值 =", ct[1, 3], "（預期 5.3088，容差 0.001）\n")
cat("結果：", ifelse(abs(ct[1, 3] - 5.3088) < 0.001, "通過", "未通過"), "\n")
