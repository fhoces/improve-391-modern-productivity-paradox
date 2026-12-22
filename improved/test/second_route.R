# A second route from the workbook to the numbers, with other packages (readxl, lm, sandwich). Compares with out/results_main.csv.
# Usage: Rscript test/second_route.R <workbook> <folder with results_main.csv>
a <- commandArgs(TRUE); suppressMessages({library(readxl); library(sandwich)})
d <- as.data.frame(suppressMessages(read_excel(a[1], sheet = "annual"))); d$date <- as.integer(d$date)
q <- as.data.frame(suppressMessages(read_excel(a[1], sheet = "quarterly", skip = 1))); q <- q[grepl("^[0-9]{4}:Q[1-4]$", q$date), ][-1, ]
for (k in c("dLP", "dY", "dhours")) q[[k]] <- as.numeric(q[[k]])
stopifnot(max(abs(q$dLP - (q$dY - q$dhours))) < 1e-8)   # the file's definition of dLP. Its readme says it is only approximate in the annual sheet
cat("quarters where dLP = dY - dhours:", nrow(q), " largest gap in the annual sheet:", max(abs((d$dLP - (d$dY - d$dhours))[-1])), "\n")
d <- d[d$date >= 1948 & d$date <= 2016, ]; stopifnot(nrow(d) == 69)
r <- read.csv(file.path(a[2], "results_main.csv")); mx <- 0
for (s in list(c("LP","dLP"), c("TFP","dtfp"), c("TFPua","dtfp_util"))) {
  v <- as.numeric(d[[s[2]]]); m <- stats::filter(v, rep(1/10, 10), sides = 1)   # mean of a year and the nine before it
  x <- m[10:59]; y <- m[20:69]; f <- lm(y ~ x); dec <- ((1958:2007) %/% 10)
  got <- c(coefficient = coef(f)[[2]], constant = coef(f)[[1]], r_squared = summary(f)$r.squared, observations = nobs(f))
  put <- function(n, V) { z <- sqrt(diag(V)); got[paste0("se_coefficient_", n)] <<- z[2]; got[paste0("se_constant_", n)] <<- z[1] }
  for (l in c(1,2,3,4,10)) put(paste0("newey_west_", l), NeweyWest(f, lag = l, prewhite = FALSE, adjust = TRUE))
  put("robust", vcovHC(f, type = "HC1")); put("cluster_decade", vcovCL(f, cluster = dec, type = "HC1"))
  q <- r[r$series == s[1], ]; stopifnot(setequal(names(got), q$item)); mx <- max(mx, abs(got[q$item] - q$value))
  cat(s[1], sprintf("coefficient %.6f constant %.6f se(1 lag) %.6f\n", got["coefficient"], got["constant"], got["se_coefficient_newey_west_1"]))
}
cat("numbers compared:", nrow(r), " largest difference:", format(mx), "\n"); stopifnot(mx < 1e-8)
