from __future__ import annotations
import numpy as np
import pandas as pd
from .modeling import fit_elastic_net


def bootstrap_coefficients(X: pd.DataFrame, y: pd.Series, n_bootstrap: int = 1000, seed: int = 2026) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    reference = fit_elastic_net(X, y, seed, class_weight=None)
    names = list(reference.feature_names)
    samples = []
    for b in range(n_bootstrap):
        idx = rng.integers(0, len(X), len(X))
        model = fit_elastic_net(
            X.iloc[idx].reset_index(drop=True),
            y.iloc[idx].reset_index(drop=True),
            seed + b + 1,
            class_weight=None,
        )
        mapping = dict(zip(model.feature_names, model.coefficients))
        samples.append([mapping.get(n, 0.0) for n in names])
    arr = np.asarray(samples)
    return pd.DataFrame({
        "feature": names,
        "coefficient_mean": arr.mean(axis=0),
        "coefficient_sd": arr.std(axis=0, ddof=1),
        "positive_fraction": (arr > 0).mean(axis=0),
        "negative_fraction": (arr < 0).mean(axis=0),
    })
