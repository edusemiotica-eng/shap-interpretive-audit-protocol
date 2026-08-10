from __future__ import annotations
import numpy as np
import pandas as pd


def convergence(diagnostic: pd.DataFrame, bootstrap: pd.DataFrame, coefficients: dict) -> pd.DataFrame:
    out = diagnostic.merge(bootstrap, on="feature", how="left")
    out["model_sign"] = out["feature"].map(lambda x: int(np.sign(coefficients.get(x, 0.0))))
    out["bootstrap_sign"] = np.sign(out["coefficient_mean"]).astype(int)
    out["directionally_concordant"] = out["model_sign"] == out["bootstrap_sign"]
    return out
