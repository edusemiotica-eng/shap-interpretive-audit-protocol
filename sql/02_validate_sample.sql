SELECT
  COUNT(*) AS n_rows,
  COUNT(*) - COUNT(target_productividad_aumento) AS missing_outcome,
  COUNTIF(target_productividad_aumento = 1) AS outcome_positive,
  COUNTIF(target_productividad_aumento = 0) AS outcome_negative,
  COUNT(DISTINCT target_productividad_aumento) AS outcome_levels
FROM `PROJECT.DATASET.base_xai_productividad_modelo_a_depurado`;
