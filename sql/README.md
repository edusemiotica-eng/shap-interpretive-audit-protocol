# BigQuery SQL templates

These queries document the verified analytical-table transformation and public
validation checks without exposing the protected cloud project. Replace only
the uppercase `PROJECT.DATASET` placeholders inside an authorized environment.

The scripts are intentionally read-only except `01_create_analytic_dataset.sql`.
Do not run the creation query against production without institutional approval
and a confirmed destination. Repository examples never require BigQuery access.
