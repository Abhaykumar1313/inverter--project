
# Data Dictionary (Simulated Dataset)

| Field | Unit | Meaning | Source | Expected range |
|---|---|---|---|---|
| time_s | s | Sample timestamp | Simulated | 0 to 2 |
| voltage_V | V | Instantaneous output voltage | Simulated | -400 to +400 |
| current_A | A | Instantaneous load current | Simulated | -15 to +15 |
| load_W | W | Test load | Simulated | 0 to 2000 |

## Data quality handling
- Missing values (NaN): rows are dropped and logged.
- Values outside +/-500 V: flagged as invalid.
- Files shorter than one full cycle (20 ms at 50 Hz): rejected.
