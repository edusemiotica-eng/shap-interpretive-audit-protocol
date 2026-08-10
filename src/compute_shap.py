from __future__ import annotations
import numpy as np


def linear_logit_shap(transformed: np.ndarray, coefficients: np.ndarray, background_mean: np.ndarray) -> np.ndarray:
    """Exact interventional attribution for a linear logit on its link scale."""
    return (transformed - background_mean) * coefficients
