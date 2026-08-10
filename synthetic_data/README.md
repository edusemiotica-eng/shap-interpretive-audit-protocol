# Synthetic-data generator

Run `python synthetic_data/generate_synthetic_data.py` from the repository root.
The fixed seed recreates `data/synthetic_dataset.csv` deterministically.

The generator preserves only the public sample size, analytical field names,
and outcome marginal. It does not ingest, shuffle, or transform participant
records, and its results are not evidence for the manuscript's findings.
