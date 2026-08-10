from pathlib import Path
import pandas as pd
import numpy as np

from src.compute_shap import linear_logit_shap
from src.modeling import fit_elastic_net
from src.run_pipeline import run

ROOT=Path(__file__).resolve().parents[1]

def test_synthetic_dataset_is_public_safe():
    df=pd.read_csv(ROOT/"data"/"synthetic_dataset.csv")
    assert len(df)==312
    assert df.shape[1] == 36
    assert df["target_productividad_aumento"].value_counts().to_dict() == {1: 260, 0: 52}
    assert "target_productividad_aumento" in df
    forbidden={"nombre","correo","email","organizacion","empresa_nombre"}
    assert not forbidden.intersection({c.lower() for c in df.columns})

def test_required_public_paths_exist():
    for path in ["README.md","CITATION.cff","data/DATA_ACCESS.md","dictionary/public_variable_dictionary.csv","notebooks/02_synthetic_pipeline_demo.ipynb","src/run_pipeline.py","synthetic_data/generate_synthetic_data.py"]:
        assert (ROOT/path).exists(), path


def test_linear_logit_attributions_are_additive():
    df = pd.read_csv(ROOT / "data" / "synthetic_dataset.csv")
    X = df.drop(columns=["target_productividad_aumento"])
    y = df["target_productividad_aumento"]
    bundle = fit_elastic_net(X, y)
    values = linear_logit_shap(
        bundle.transformed, bundle.coefficients, bundle.background_mean
    )
    centered_logit = (bundle.transformed - bundle.background_mean) @ bundle.coefficients
    assert np.allclose(values.sum(axis=1), centered_logit)


def test_pipeline_writes_complete_example(tmp_path):
    summary = run(
        str(ROOT / "data" / "synthetic_dataset.csv"), str(tmp_path), n_bootstrap=3
    )
    assert summary["original_predictors"] == 35
    assert summary["transformed_features"] == 129
    assert summary["train_n"] == 234
    expected = {
        "global_shap_importance.csv", "dummy_activation_diagnostic.csv",
        "bootstrap_stability.csv", "convergence_analysis.csv",
        "causal_aipw_summary.csv", "transformed_feature_names.csv",
        "pipeline_summary.json",
    }
    assert expected.issubset({p.name for p in tmp_path.iterdir()})


def test_no_private_cloud_identifier_or_obvious_secret_in_public_text():
    public_suffixes = {".md", ".py", ".sql", ".yml", ".yaml", ".toml", ".json"}
    combined = "\n".join(
        p.read_text(encoding="utf-8", errors="ignore")
        for p in ROOT.rglob("*")
        if p.is_file() and p.suffix.lower() in public_suffixes and ".git" not in p.parts
    ).lower()
    forbidden = ("isade" + "-" + "495316", "iseade" + "2026", "private" + "_" + "key")
    assert not any(token in combined for token in forbidden)
