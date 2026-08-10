-- Documentation-only template. Replace source placeholders only inside the protected project.
CREATE OR REPLACE TABLE `PROJECT.DATASET.base_xai_productividad_modelo_a_depurado` AS
SELECT * EXCEPT(barrera_preocupaciones_eticas, indice_barreras_ia)
FROM `PROJECT.DATASET.base_xai_productividad_modelo_a`;
