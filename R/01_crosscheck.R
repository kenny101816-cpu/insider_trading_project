# 01_crosscheck.R：用 R 獨立重算 Python 的主要結果，並做 bootstrap 信賴區間
library(sandwich)
library(lmtest)

# ---- 1. 日曆時間投資組合：alpha 與 Newey-West t 值（T09）----
port <- read.csv("outputs/calendar_portfolio.csv")
py_ct <- read.csv("outputs/calendar_alpha_python.csv", fileEncoding = "UTF-8", check.names = FALSE)
res <- data.frame()
for (col in c("ALL", "BIG", "SMALL")) {
  port$Y <- port[[col]] - port$RF
  for (m in c("CAPM", "FF3")) {
    f <- if (m == "CAPM") Y ~ MKTRF else Y ~ MKTRF + SMB + HML
    fit <- lm(f, data = port)
    ct <- coeftest(fit, vcov = NeweyWest(fit, lag = 8, prewhite = FALSE, adjust = FALSE))
    res <- rbind(res, data.frame(portfolio = col, model = m, alpha = ct[1, 1], t = ct[1, 3]))
    if (m == "FF3") { cat("\n", col, "FF3 完整係數：\n"); print(round(ct, 5)) }
  }
}
print(res)
cat("T09 alpha 最大差距：", max(abs(res$alpha - py_ct[["日alpha"]])),
    "　t 值最大差距：", max(abs(res$t - py_ct[["t值"]])), "\n")

# ---- 2. 截面 t 檢定（T10）----
ev <- read.csv("data/processed/events_final.csv", fileEncoding = "UTF-8")
py_car <- read.csv("outputs/car_main.csv", fileEncoding = "UTF-8", check.names = FALSE)
r2 <- data.frame()
for (g in c("全部", "大型", "小型")) {
  sub <- if (g == "全部") ev else ev[ev$SIZE == g, ]
  for (h in c(5, 20, 60)) {
    x <- na.omit(sub[[paste0("CAR", h, "_W")]])
    r2 <- rbind(r2, data.frame(group = g, h = h, mean = mean(x), t = unname(t.test(x, mu = 0)$statistic)))
  }
}
cat("T10 平均 CAR 最大差距：", max(abs(r2$mean - py_car[["平均CAR"]])),
    "　t 值最大差距：", max(abs(r2$t - py_car[["t值"]])), "\n")

# ---- 3. Bootstrap 95% 信賴區間（CAR60）----
set.seed(20261212)
B <- 1000
big <- na.omit(ev$CAR60_W[ev$SIZE == "大型"])
small <- na.omit(ev$CAR60_W[ev$SIZE == "小型"])
all <- na.omit(ev$CAR60_W)
bm <- function(x) replicate(B, mean(sample(x, replace = TRUE)))
d_diff <- replicate(B, mean(sample(small, replace = TRUE)) - mean(sample(big, replace = TRUE)))
boot <- data.frame(
  target = c("全部", "大型", "小型", "小型-大型"),
  mean = c(mean(all), mean(big), mean(small), mean(small) - mean(big)),
  rbind(quantile(bm(all), c(.025, .975)), quantile(bm(big), c(.025, .975)),
        quantile(bm(small), c(.025, .975)), quantile(d_diff, c(.025, .975)))
)
print(boot)
write.csv(res, "outputs/calendar_alpha_r.csv", row.names = FALSE)
write.csv(boot, "outputs/bootstrap_car60.csv", row.names = FALSE, fileEncoding = "UTF-8")
cat("種子：20261212　重抽次數：", B, "\n")