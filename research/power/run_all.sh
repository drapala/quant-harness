#!/bin/bash
# Re-run every power curve in research/power (real panels from nowcast-spike, synthetic panels from panels/).
set -u
B=~/projects/personal/keranos/out/nowcast-spike
cd "$(dirname "$0")/../.."
R="0.03,0.05,0.08,0.10,0.12,0.15,0.20,0.25"
run(){ n=$1; shift; uv run -q --with numpy --with scipy python lib/power.py "$@" --rhos $R --json research/power/$n.json > research/power/$n.txt 2>&1; }
run E8  $B/e8/events_e8.csv   --company lr --period e --signal signal &
run E10 $B/e10/events_e10.csv --company lr --period e --signal signal &
run J9  $B/j9/events_j9.csv   --company lr --period e --signal j9 &
run I10 $B/i10/events_i10.csv --company lr --period e --signal excess --profile 21d &
run syn_200x9_12m  research/power/panels/syn_200x9.csv  --company c --period t --signal s &
run syn_200x30_12m research/power/panels/syn_200x30.csv --company c --period t --signal s &
run syn_200x36_21d research/power/panels/syn_200x36_flow.csv --company c --period t --signal s --profile 21d &
wait
