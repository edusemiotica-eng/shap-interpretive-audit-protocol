# A Multilayer Audit Protocol for SHAP under One-Hot Encoding

Public, versioned repository package for the manuscript **A multilayer audit
protocol for SHAP under one-hot encoding**.

## Scope

This repository contains public-safe materials for inspecting and executing:

1. documentary closure of categorical variables;
2. dummy-activation diagnostics for one-hot encoded features;
3. auxiliary bootstrap analysis of coefficient sensitivity;
4. directional concordance across related refits; and
5. a separately stated observational causal estimation layer.

The participant-level dataset is not included. Although direct identifiers were
removed before analysis, occupational, demographic, organizational, and
geographic combinations retain a residual risk of re-identification.

## Version status

This tree contains the executable package for v1.2.0. The archived v1.1.0
release is historical and should not be described as an executable package.
The reserved version-specific v1.2.0 DOI is
https://doi.org/10.5281/zenodo.21879047. It becomes registered when the Zenodo
record is published. The concept DOI in the Citation section resolves to the
latest published version.

## Public package contents

- `config/`: model and split settings.
- `dictionary/`: public variable inventory for the synthetic workflow.
- `data/`: synthetic execution dataset and controlled-access documentation.
- `docs/`: protocol and repository-scope notes.
- `ethics/`: release boundary for protected ethics materials.
- `sql/`: parameterized BigQuery provenance, validation, and privacy templates.
- `src/`: predictive, SHAP, stability, convergence, and AIPW modules.
- `notebooks/`: public provenance note and synthetic demonstration.
- `outputs/example/`: outputs generated only from the synthetic dataset.
- `submission/`: draft PeerJ statements, blank bilingual questionnaires,
  corrected Figure 1, Supplementary Figure S1, the methodological workbook,
  and the release checklist.
- `tests/`: execution, additivity, completeness, and privacy checks.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python synthetic_data/generate_synthetic_data.py
python -m src.run_pipeline --data data/synthetic_dataset.csv --bootstrap 1000
python -m pytest -q
```

The recommended execution path is `notebooks/02_synthetic_pipeline_demo.ipynb`
or the modular `src/` pipeline. The original empirical notebook is excluded; a
public-safe provenance record documents its verified settings.

The synthetic dataset preserves only the published sample size, 35-predictor
schema, and binary-outcome marginal (260/52). Predictor values and every
row-level combination are simulated. It cannot reproduce the manuscript's
associations, coefficients, SHAP values, or causal estimates.

## Protected data

The protected analytical dataset is stored in an institutionally controlled
Google BigQuery environment. Direct access is not provided through this
repository. Qualified researchers may request a purpose-limited, reduced, and
anonymized extract under `data/DATA_ACCESS.md`.

## Citation

The version-independent Zenodo concept DOI is
https://doi.org/10.5281/zenodo.20875478 and always resolves to the latest
published version. The historical v1.1.0 version DOI is
https://doi.org/10.5281/zenodo.20875479. The reserved version-specific v1.2.0
DOI is https://doi.org/10.5281/zenodo.21879047.

## License

Source code is released under the MIT License. Non-code research materials
remain subject to the rights described in `NOTICE.md`.
