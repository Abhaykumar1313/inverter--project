# Single-Phase Inverter Output Performance Analysis (Team 19)

Linux-based Python application that analyses simulated single-phase inverter
output waveforms and reports RMS voltage, peak, frequency and THD, and flags
deviations from configured limits.

## Structure
- data/raw: simulated CSV datasets (6 test cases)
- src: generate_data.py, analyze.py
- config: limits.conf
- scripts: run_analysis.sh (run by cron hourly)
- logs, reports: generated outputs
- docs: data dictionary

## Run
    source venv/bin/activate
    python3 src/generate_data.py
    python3 src/analyze.py data/raw/inverter_normal.csv
    ./scripts/run_analysis.sh

Note: all data is simulated, not measured.
