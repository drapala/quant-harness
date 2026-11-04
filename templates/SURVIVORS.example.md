# Survivors sent to the holdout (frozen before any holdout run)

Rules: fishing/PROTOCOL.md (rule 6). One run per survivor. The definitions below are frozen. Do not change them after
seeing a holdout number.

## S1: F1 payout change, 21 trading days, total return (frozen 2026-11-04)

- Search result (fishing/ledger.csv, "F1 M_payout_chg 21d total"): 4,201 events, rho 0.068, company-block p 0.001,
  Fama-MacBeth NW2 p < 0.001, same sign in 2023, 2024 and 2025. Survivors from the same search counted as this one
  finding: M_payout_chg 5d total, 21d price-only, M_rd_chg 21d total (fishing/ledger.csv). 52 F1 tries in the search.
- Signal: payout per quota of the month (DY + amortization, times NAV per quota, from the CVM monthly report)
  divided by the mean payout of the 3 previous monthly reports. Each previous report must have been delivered on or
  before the delivery date of the current one.
- Event date: Data_Entrega of the monthly report. One event per fund and delivery month (the latest delivery wins).
- Return: buy at the open of the first trading day after delivery, sell at the close of trading day 21, plus
  distributions with an ex-day inside the window, minus the equal-weight mean of the universe over the same window.
  Drop the event if any day moves more than 15% (distribution-adjusted).
- Universe: price on at least 80% of the 21 trading days before the start, mean daily volume above R$ 200k over those
  days. Benchmark needs at least 10 funds.
- Implementation: fii/f1/f1lib.py, fii/f1/signals.py (M_payout_chg), as used by fii/f1/run_scores.py in the search.
  Constants WINDOWS, SPIKE, MIN_PRESENCE, MIN_VOL, LOOKBACK stay as they are.
- Holdout sample: delivery dates 2017-01-01..2022-12-31 (CVM monthly reports start in 2016; three lags are needed).
  Prices: fishing/holdout-data/COTAHIST_A2016..A2022 (2016 only for lags and the universe filter).
- What the holdout run must rebuild with the SAME rules, on holdout-period data: the fund-to-ticker map (exact ISIN
  join on the COTAHIST ISIN field, closest price/NAV to 1 when several CNPJs claim a ticker), and the per-fund ex-day
  offset. A fund that left the market before 2023 must be included. If a CVM field used by the signal is missing or
  renamed in older files, map the renamed column; if it does not exist, stop and report. Do not substitute another field.
- Pass (all three): rho > 0; company-block p < 0.05 (one survivor sent); rho >= 0.034 (half the search value).
- Report only: the same statistics for 5 days, and the mean abnormal return of the bottom decile of the signal (the
  biggest cuts) against the rest, in both samples.
