# Multilayer SHAP Interpretive Audit Protocol

Public, versioned repository package for the manuscript:

**Distinguishing Substantive Signal from One-Hot Encoding Artefact in SHAP-Based Explainability: A Multilayer Protocol with Application to AI Adoption Research**

## Scope

This repository contains the public-safe materials needed to inspect and execute the methodological workflow:

1. documentary closure of categorical variables;
2. dummy-activation diagnostics for one-hot encoded features;
3. bootstrap parametric stability;
4. SHAP–coefficient convergence analysis;
5. separated observational causal estimation.

The original participant-level dataset is **not included**. It was collected confidentially, direct identifiers were removed before the analytical dataset was constructed, and residual re-identification risk remains because the analytical dataset contains occupational, demographic, organizational, and geographic quasi-identifiers.

## Repository contents

- `manuscript/`: submitted manuscript source.
- `ethics/`: ethics approval, questionnaire, consent/de-identification documentation.
- `dictionary/`: final variable dictionary, category codebook, documentary-closure workbook, and aggregate marginal frequencies.
- `data/`: a synthetic execution dataset and data-access documentation.
- `sql/`: BigQuery provenance, validation, snapshot, privacy-audit, and repository-support queries.
- `src/`: reference Python implementation of the predictive, SHAP, stability, convergence, and AIPW layers.
- `notebooks/`: sanitized original empirical notebook plus an executable synthetic-data demonstration.
- `outputs/example/`: example outputs generated from the synthetic dataset.
- `submission/`: text blocks and checklist for PeerJ Computer Science.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python synthetic_data/generate_synthetic_data.py
python -m src.run_pipeline --data data/synthetic_dataset.csv --bootstrap 100
```

The recommended public execution path is `notebooks/02_synthetic_pipeline_demo.ipynb` or the modular `src/` pipeline. The sanitized original notebook is retained for provenance and requires authorized BigQuery access.

The synthetic dataset preserves the empirical **marginal counts** of the categorical variables while independently shuffling each column. It is intended only to test the code path. It cannot reproduce the manuscript's associations, model coefficients, SHAP values, or causal estimates.

## Protected data

The protected analytical dataset is stored in a secure Google BigQuery environment. Access is not provided through this repository. See `data/DATA_ACCESS.md` and `PRIVATE_FILES_NOT_INCLUDED.md`.

## Citation

See `CITATION.cff`. After creating the GitHub release and Zenodo deposit, replace the repository placeholder and add the assigned DOI.

## License

Source code is released under the MIT License. Non-code research materials remain subject to the rights described in `NOTICE.md`.
