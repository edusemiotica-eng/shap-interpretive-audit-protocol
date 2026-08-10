from __future__ import annotations
import argparse, json
from pathlib import Path
import pandas as pd
from sklearn.metrics import accuracy_score, balanced_accuracy_score, roc_auc_score
from sklearn.model_selection import train_test_split
from .modeling import fit_elastic_net
from .compute_shap import linear_logit_shap
from .dummy_activation_diagnostic import audit_dummy_activation
from .bootstrap_stability import bootstrap_coefficients
from .convergence_analysis import convergence
from .causal_aipw import aipw_binary


def run(data_path: str, output_dir: str, n_bootstrap: int = 1000):
    df = pd.read_csv(data_path)
    target = "target_productividad_aumento"
    X, y = df.drop(columns=[target]), df[target].astype(int)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    model = fit_elastic_net(X_train, y_train)
    transformed_test = model.pipeline.named_steps["preprocessor"].transform(X_test)
    shap = linear_logit_shap(
        transformed_test, model.coefficients, model.background_mean
    )
    diagnostic = audit_dummy_activation(
        transformed_test, shap, model.feature_names
    )
    bootstrap = bootstrap_coefficients(X, y, n_bootstrap)
    coefficients = dict(zip(model.feature_names, model.coefficients))
    conv = convergence(diagnostic, bootstrap, coefficients)
    causal_covariates = [c for c in ["edad", "genero", "nivel_educativo", "sector_productivo", "nivel_responsabilidad"] if c in df]
    causal = aipw_binary(df, "empresa_proporciona_recursos_ia", target, causal_covariates)
    probability = model.pipeline.predict_proba(X_test)[:, 1]
    prediction = (probability >= 0.5).astype(int)
    metrics = {
        "roc_auc": float(roc_auc_score(y_test, probability)),
        "accuracy": float(accuracy_score(y_test, prediction)),
        "balanced_accuracy": float(balanced_accuracy_score(y_test, prediction)),
    }
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame({"feature": model.feature_names, "mean_abs_shap": abs(shap).mean(axis=0)}).sort_values("mean_abs_shap", ascending=False).to_csv(out / "global_shap_importance.csv", index=False)
    diagnostic.to_csv(out / "dummy_activation_diagnostic.csv", index=False)
    bootstrap.to_csv(out / "bootstrap_stability.csv", index=False)
    conv.to_csv(out / "convergence_analysis.csv", index=False)
    pd.DataFrame([causal]).to_csv(out / "causal_aipw_summary.csv", index=False)
    pd.DataFrame({"feature": model.feature_names}).to_csv(
        out / "transformed_feature_names.csv", index=False
    )
    summary = {
        "n": len(df),
        "train_n": len(X_train),
        "holdout_n": len(X_test),
        "original_predictors": X.shape[1],
        "transformed_features": len(model.feature_names),
        "bootstrap_replicates": n_bootstrap,
        "split": "75/25 stratified; random_state=42",
        "model": "Elastic Net logistic regression; C=0.05; l1_ratio=0.1",
        "bootstrap_model": "full-sample auxiliary refits; unweighted class specification",
        "data_type": "synthetic",
        "holdout_metrics": metrics,
    }
    (out / "pipeline_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary


def main():
    p=argparse.ArgumentParser(); p.add_argument("--data", required=True); p.add_argument("--output", default="outputs/example"); p.add_argument("--bootstrap", type=int, default=1000)
    args=p.parse_args(); print(json.dumps(run(args.data,args.output,args.bootstrap),indent=2))

if __name__ == "__main__": main()
