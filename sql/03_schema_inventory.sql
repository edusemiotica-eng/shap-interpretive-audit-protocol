-- Expected result: 36 columns (one outcome plus 35 predictors).
SELECT
  ordinal_position,
  column_name,
  data_type,
  is_nullable
FROM `PROJECT.DATASET.INFORMATION_SCHEMA.COLUMNS`
WHERE table_name = 'base_xai_productividad_modelo_a_depurado'
ORDER BY ordinal_position;
