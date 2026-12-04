# Axis: look-ahead and point-in-time (quant)

Use with audit-convergence on any result that links a signal to a return. Found the blocking A2c issue (2026-11-04).

## Prompt template

```
Look-ahead audit ROUND {N}. Find any way the result uses information that was not public at the trade date, or any way
the timing assumptions inflate the result. Be adversarial.

**DO NOT edit, create, or delete any files outside your scratch directory {scratch}.**

SCOPE: {scope}
THREAT MODEL: {threat_model}
SCOPE LIMITS: {scope_limits}. Restating a written limit is not a finding; MEASURING its effect is.

CHECKS:
1. Real publication dates. For each event period, find the earliest archived evidence that the signal was public
   (Internet Archive captures of the portal and API, file metadata such as xlsx core.xml or PDF CreationDate, last-modified
   stamps). Build a table period -> evidence -> days relative to the trade entry. Count periods where the data came after
   the entry.
2. Re-score at the evidenced dates (entry at the evidenced date and one day later). Report the pre-registered statistics.
3. Event-date curve: re-score with the event date moved over a wide range (for example -60..+90 days). A reaction to
   publication peaks at the real date. A flat curve means a slow factor, not an event.
4. Revisions: compare the first published values with the final values, if any early version is archived.
5. Mapping look-ahead: entity-to-company maps built today (subsidiaries, roots, tickers). Any link that did not exist
   at the event date?
6. Window overlap between consecutive events of the same company.
7. LLM / text-extraction memory leak (when AGENTS rule 12 applies): inspect a random sample of at least 20 prompts
   actually sent to the model. Verify that company names, tickers, CNPJs, dates, and identifying subsidiary/product
   strings were masked before inference, that the model ID + prompt + schema match the pre-join frozen sha256, and that
   no post-event filing or restated text leaked into the input.

For each finding: evidence, before/after numbers, file:line, severity. Under 900 words.
State "ROUND {N} ZERO FINDINGS" or list at least one real issue. Do not manufacture issues.
```
