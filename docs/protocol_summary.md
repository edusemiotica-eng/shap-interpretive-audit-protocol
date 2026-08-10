# Protocol summary

The public implementation separates five questions that should not be conflated:

1. whether every categorical level is documented;
2. whether one-hot activation agrees with the direction of its attribution;
3. whether regularized coefficients are stable under bootstrap resampling;
4. whether coefficient direction, SHAP behavior, and stability evidence converge;
5. whether a separately stated observational causal analysis is supportable.

The predictive model is an Elastic Net logistic regression. For this linear
model, attributions are computed exactly on the logit scale as
`(x - background mean) * coefficient`. Synthetic outputs illustrate the audit
structure only and must never be substituted for empirical estimates.

The AIPW module is an illustrative, non-cross-fitted implementation for testing
the public code path. Its synthetic estimate is not causal evidence. Any
empirical causal claim additionally requires defensible exchangeability,
positivity, consistency, temporal ordering, nuisance-model diagnostics, and a
prespecified sensitivity analysis.
