-- Read-only metadata record for an authorized audit log.
SELECT
  table_catalog,
  table_schema,
  table_name,
  table_type,
  creation_time,
  ddl
FROM `PROJECT.DATASET.INFORMATION_SCHEMA.TABLES`
WHERE table_name IN (
  'base_xai_productividad_modelo_a',
  'base_xai_productividad_modelo_a_depurado'
)
ORDER BY table_name;
