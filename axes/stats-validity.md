# Axis: statistical validity (quant)

Use with audit-convergence on any p-value from a panel of companies over time. Found the invalid A2c null (2026-11-04).

## Prompt template

```
Statistical-validity audit ROUND {N}. Decide whether the reported p-value is valid for its null, and whether the effect
survives the dependence in the data. Be adversarial.

**DO NOT edit, create, or delete any files outside your scratch directory {scratch}.**

SCOPE: {scope}
THREAT MODEL: {threat_model}
SCOPE LIMITS: {scope_limits}. "The sample is small" is not a finding; a measured p under a correct null is.

CHECKS:
1. Null validity: autocorrelation of the signal and of the return inside each company; between-company and
   within-company parts of the correlation; p under a company-block permutation and a circular shift in time.
2. Fama-MacBeth: correlation per period, mean, Newey-West t (lags 1-3), share of positive periods.
3. Concentration: the result without each company and without each sector. Does one removal cross the bar?
4. Sidedness: one-sided and two-sided p; does the pre-registration allow the one used?
5. Multiple testing: count every market test on the same data family, and check the file times of the
   pre-registration against the first computed return.
6. Bootstrap the economic spread by period (block bootstrap). Count positive periods.
7. Rough net-of-cost size: turnover, fees, spread, borrow for a short leg.

For each finding: evidence, numbers with the script path, file:line, severity. Under 900 words.
State "ROUND {N} ZERO FINDINGS" or list at least one real issue. Do not manufacture issues.
```
