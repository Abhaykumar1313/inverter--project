#!/bin/bash
cd ~/inverter_project
source venv/bin/activate
ts=$(date +%F_%H-%M)
for f in data/raw/*.csv; do
  echo "$(date) $f $(python3 src/analyze.py $f)" >> logs/run_$ts.log
done
grep ALERT logs/run_$ts.log > reports/alerts_$ts.txt
