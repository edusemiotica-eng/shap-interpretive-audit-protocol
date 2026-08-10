from pathlib import Path

import numpy as np
import pandas as pd

SEED = 20260810
N = 312

CATEGORY_CODES = {
    "antiguedad_uso_ia": [1, 2, 3, 4],
    "barrera_falta_acceso": [0, 1],
    "barrera_falta_capacitacion": [0, 1],
    "barrera_falta_conocimiento": [0, 1],
    "barrera_falta_tiempo": [0, 1],
    "barrera_politicas_restrictivas": [0, 1],
    "barrera_precio_herramientas": [0, 1],
    "barrera_resistencia_cambio": [0, 1],
    "barrera_riesgo_perdida_empleo": [0, 1],
    "conciencia_organizacional_ia": [1, 2, 3, 4, 5],
    "dominio_habilidades_ia": [1, 2, 3, 4, 5],
    "edad": [1, 2, 3, 4, 5, 6],
    "empresa_proporciona_recursos_ia": [0, 1],
    "frecuencia_uso_ia": [1, 2, 3, 4],
    "genero": [1, 2],
    "impacto_ia_desempeno_sin_barreras": [1, 2, 3, 4],
    "impacto_ia_negocio_sin_barreras": [1, 2, 3, 4],
    "modalidad_contratacion": [1, 2, 3],
    "necesidad_formacion_continua": [2, 3, 4, 5],
    "ninguna_preocupacion_etica": [0, 1],
    "nivel_educativo": [2, 3, 4, 5],
    "nivel_responsabilidad": [1, 2, 3, 4, 5, 6, 7],
    "nivel_uso_ia": [2, 3, 4, 5],
    "preocupacion_falta_transparencia": [0, 1],
    "preocupacion_impacto_empleos": [0, 1],
    "preocupacion_privacidad_datos": [0, 1],
    "preocupacion_sesgo_algoritmos": [0, 1],
    "preparacion_academica_ia": [1, 2, 3, 4, 5],
    "sector_productivo": [1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15],
    "sin_barreras_adopcion": [0, 1],
    "tamano_empresa": [1, 2, 3, 4],
    "tiempo_laboral": [1, 2, 3, 4, 5],
    "tipo_decision_laboral": [1, 2, 3, 4],
    "ubicacion_empresa": [1, 2, 3, 4, 5, 6, 8, 12, 14, 15],
}


def _balanced_categories(rng: np.random.Generator, codes: list[int]) -> np.ndarray:
    values = np.resize(np.asarray(codes, dtype=int), N)
    rng.shuffle(values)
    return values


def main() -> None:
    rng = np.random.default_rng(SEED)
    data = {
        variable: _balanced_categories(rng, codes)
        for variable, codes in CATEGORY_CODES.items()
    }
    data["indice_autoeficacia_ia"] = rng.normal(0, 1, N)
    logit = (
        1.25
        + 0.45 * data["empresa_proporciona_recursos_ia"]
        + 0.30 * data["indice_autoeficacia_ia"]
        - 0.25 * data["barrera_falta_capacitacion"]
    )
    latent_score = logit + rng.logistic(0, 1, N)
    outcome = np.zeros(N, dtype=int)
    outcome[np.argsort(latent_score)[-260:]] = 1
    data["target_productividad_aumento"] = outcome
    df = pd.DataFrame(data)
    columns = ["target_productividad_aumento"] + [
        column for column in df if column != "target_productividad_aumento"
    ]
    output = Path(__file__).resolve().parents[1] / "data" / "synthetic_dataset.csv"
    output.parent.mkdir(exist_ok=True)
    df[columns].to_csv(output, index=False)
    print(output)


if __name__ == "__main__":
    main()
