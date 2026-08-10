# Repository completeness audit

Audit date: 10 August 2026

## Verified historical state

The `main` branch and tag `v1.1.0` each contain only 12 tracked root files. The
directories and executable materials described by their README and manifest are
not present in either tree.

## Reconstruction state on `prep/v1.2.0`

The public-safe executable layer has been reconstructed: source modules, model
configuration, synthetic generator and dataset, variable inventory, SQL
templates, provenance note, demonstration notebook, example outputs, tests,
data-access terms, and submission drafts.

The empirical notebook, participant data, signed ethics approval, consent
records, and manuscript working files are not included. Public-safe blank
Spanish and English questionnaire reconstructions, corrected Figure 1,
Supplementary Figure S1, and the methodological workbook are included after
content and privacy review.

## Release gate

Do not publish v1.2.0 until:

1. tests pass in the declared Python 3.12 environment;
2. a human checks labels and statements against the final manuscript;
3. no private or participant-level information is present;
4. the manifest is regenerated from the actual release tree;
5. manuscript, README, CITATION, GitHub, and Zenodo use consistent metadata; and
6. the downloaded Zenodo archive is compared with the GitHub release.
