from __future__ import annotations

from dataclasses import dataclass
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


@dataclass
class ModelBundle:
    pipeline: Pipeline
    feature_names: np.ndarray
    coefficients: np.ndarray
    intercept: float
    transformed: np.ndarray
    background_mean: np.ndarray


def fit_elastic_net(
    X: pd.DataFrame,
    y: pd.Series,
    random_state: int = 42,
    class_weight: str | None = "balanced",
) -> ModelBundle:
    numeric = [c for c in X.columns if c.startswith("indice_")]
    categorical = [c for c in X.columns if c not in numeric]
    preprocessor = ColumnTransformer([
        ("num", Pipeline([("imputer", SimpleImputer(strategy="median")), ("scaler", StandardScaler())]), numeric),
        ("cat", Pipeline([("imputer", SimpleImputer(strategy="most_frequent")), ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False))]), categorical),
    ])
    model = LogisticRegression(
        solver="saga", C=0.05, l1_ratio=0.1,
        class_weight=class_weight, max_iter=5000, random_state=random_state,
    )
    pipeline = Pipeline([("preprocessor", preprocessor), ("classifier", model)])
    pipeline.fit(X, y)
    transformed = np.asarray(preprocessor.transform(X), dtype=float)
    return ModelBundle(
        pipeline=pipeline,
        feature_names=preprocessor.get_feature_names_out(),
        coefficients=model.coef_[0].copy(),
        intercept=float(model.intercept_[0]),
        transformed=transformed,
        background_mean=transformed.mean(axis=0),
    )
