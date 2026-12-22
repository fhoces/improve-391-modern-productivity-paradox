"""OLS of the ten-year average on the previous one, with the standard errors of the chapter and of the 2017 draft."""
import numpy as np
import pandas as pd
from common import OUT


def ols(x, y):
    X = np.column_stack([x, np.ones(len(x))])
    A = np.linalg.inv(X.T @ X)
    b = A @ X.T @ y
    u = y - X @ b
    r2 = 1 - (u @ u) / ((y - y.mean()) @ (y - y.mean()))
    return X, A, b, u, r2


def se_newey_west(X, A, u, lags):
    """Bartlett weights, no prewhitening, n/(n-k). With 0 lags this is the robust (HC1) standard error."""
    n, k = X.shape
    g = X * u[:, None]
    S = g.T @ g
    for l in range(1, lags + 1):
        c = g[l:].T @ g[:-l]
        S += (1 - l / (lags + 1)) * (c + c.T)
    return np.sqrt(np.diag(A @ S @ A) * n / (n - k))


def se_cluster(X, A, u, groups):
    n, k = X.shape
    g = pd.DataFrame(X * u[:, None]).groupby(groups).sum().values
    G = len(g)
    return np.sqrt(np.diag(A @ (g.T @ g) @ A) * G / (G - 1) * (n - 1) / (n - k))


def table(w):
    rows = []
    for s, d in w.groupby("series", sort=False):
        d = d.sort_values("first_year")                       # the lags follow the years
        X, A, b, u, r2 = ols(d.x_previous.values, d.y_next.values)
        se = {f"newey_west_{l}": se_newey_west(X, A, u, l) for l in (1, 2, 3, 4, 10)}
        se["robust"] = se_newey_west(X, A, u, 0)
        se["cluster_decade"] = se_cluster(X, A, u, (d.first_year.values // 10) * 10)
        rows += [(s, "coefficient", b[0]), (s, "constant", b[1]), (s, "observations", len(d)), (s, "r_squared", r2)]
        for k, v in se.items():
            rows += [(s, f"se_coefficient_{k}", v[0]), (s, f"se_constant_{k}", v[1])]
    return pd.DataFrame(rows, columns=["series", "item", "value"])


if __name__ == "__main__":
    for name in ("main", "alternative"):
        t = table(pd.read_csv(OUT / f"windows_{name}.csv"))
        t.to_csv(OUT / f"results_{name}.csv", index=False)
