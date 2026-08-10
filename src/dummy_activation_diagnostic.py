from __future__ import annotations
import numpy as np
import pandas as pd


def audit_dummy_activation(Xt: np.ndarray, shap_values: np.ndarray, feature_names) -> pd.DataFrame:
    rows = []
    for j, name in enumerate(feature_names):
        values = Xt[:, j]
        is_dummy = set(np.unique(values)).issubset({0.0, 1.0})
        if not is_dummy:
            rows.append({"feature": name, "class": "numeric", "alignment": np.nan, "mean_abs_shap": float(np.mean(np.abs(shap_values[:, j])))})
            continue
        active = values == 1
        if active.sum() == 0 or (~active).sum() == 0:
            alignment = np.nan
        else:
            direction = np.sign(np.mean(shap_values[active, j]) - np.mean(shap_values[~active, j]))
            aligned = np.where(active, np.sign(shap_values[:, j]) == direction, np.sign(shap_values[:, j]) == -direction)
            alignment = float(np.mean(aligned))
        rows.append({"feature": name, "class": "dummy", "alignment": alignment, "mean_abs_shap": float(np.mean(np.abs(shap_values[:, j])))})
    return pd.DataFrame(rows).sort_values("mean_abs_shap", ascending=False)
