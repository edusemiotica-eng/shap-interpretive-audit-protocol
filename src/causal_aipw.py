from __future__ import annotations
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression


def aipw_binary(df: pd.DataFrame, treatment: str, outcome: str, covariates: list[str]) -> dict:
    X = pd.get_dummies(
        df[covariates].astype("string"), drop_first=False, dtype=float
    )
    a = df[treatment].astype(int).to_numpy()
    y = df[outcome].astype(float).to_numpy()
    ps_model = LogisticRegression(max_iter=2000).fit(X, a)
    raw_ps = ps_model.predict_proba(X)[:, 1]
    ps = np.clip(raw_ps, 0.02, 0.98)
    m1 = LogisticRegression(max_iter=2000).fit(X[a == 1], y[a == 1]).predict_proba(X)[:, 1]
    m0 = LogisticRegression(max_iter=2000).fit(X[a == 0], y[a == 0]).predict_proba(X)[:, 1]
    pseudo = m1 - m0 + a * (y - m1) / ps - (1 - a) * (y - m0) / (1 - ps)
    return {
        "estimator": "illustrative non-cross-fitted AIPW",
        "ate": float(pseudo.mean()),
        "standard_error": float(pseudo.std(ddof=1) / np.sqrt(len(df))),
        "n": int(len(df)),
        "propensity_min": float(raw_ps.min()),
        "propensity_max": float(raw_ps.max()),
        "propensity_clipped_fraction": float(np.mean(raw_ps != ps)),
    }
