# Axis: blind replication (quant)

Use with audit-convergence to check that the code computes what the pre-registration says.

## Prompt template

```
Blind-replication audit ROUND {N}. Rebuild the primary result from the pre-registration text alone, with your own code,
then reconcile event by event with the original code. Be adversarial.

**DO NOT edit, create, or delete any files outside your scratch directory {scratch}.**

PHASE A (blind): read ONLY the pre-registration(s) {prereg_paths} and the raw data {data_paths}. Do not open the
scoring code, its outputs or the results file. Write your own loader, signal, event dates, returns, drop rules,
test and verdict. Where the spec is ambiguous, take the most literal reading and write the ambiguity down. Fix your
numbers in a file before phase B.

PHASE B: open the original code and results. Join your events with theirs, list events only one side has and the
largest value differences, and say which side follows the spec. Does any difference or ambiguity change the verdict?

Under 900 words. State "ROUND {N} ZERO FINDINGS" or list at least one real issue. Do not manufacture issues.
```

Limit: this axis proves only that the code matches the spec. It cannot find a wrong spec (A2c passed this axis and
failed the look-ahead axis).
