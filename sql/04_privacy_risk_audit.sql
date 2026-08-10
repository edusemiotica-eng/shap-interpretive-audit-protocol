-- Read-only screening of small quasi-identifier cells.
-- Review the selected fields against the approved disclosure-control policy.
WITH cells AS (
  SELECT
    edad,
    genero,
    sector_productivo,
    nivel_responsabilidad,
    ubicacion_empresa,
    COUNT(*) AS cell_n
  FROM `PROJECT.DATASET.base_xai_productividad_modelo_a_depurado`
  GROUP BY 1, 2, 3, 4, 5
)
SELECT
  COUNT(*) AS quasi_identifier_cells,
  COUNTIF(cell_n < 5) AS cells_below_five,
  MIN(cell_n) AS minimum_cell_size
FROM cells;
