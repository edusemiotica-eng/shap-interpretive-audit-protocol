# Empirical-analysis provenance

The controlled cloud notebook was inspected on 10 August 2026. The final
analytical table contained 312 observations, one binary outcome, and 35
predictors after removing `barrera_preocupaciones_eticas` and
`indice_barreras_ia` from the earlier 37-predictor table.

Verified model settings:

- 75/25 stratified train/test split with `random_state=42` (234/78 rows);
- numeric median imputation and standardization;
- categorical most-frequent imputation and one-hot encoding;
- Elastic Net logistic regression with SAGA, balanced class weights,
  `C=0.05`, `l1_ratio=0.1`, and `max_iter=5000`;
- SHAP interpretation on the linear-logit scale;
- bootstrap stability and an observational causal layer reported separately.

This is a public provenance record, not an export of the protected notebook.
Project identifiers, credentials, participant-level values, saved outputs, and
private connection metadata are deliberately omitted.
