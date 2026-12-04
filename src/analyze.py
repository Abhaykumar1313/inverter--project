import sys, configparser
import numpy as np, pandas as pd

def load(path):
    df = pd.read_csv(path)
    n_raw = len(df)
    df = df.dropna()
    n_nan = n_raw - len(df)
    bad = df["voltage_V"].abs() > 500
    n_bad = int(bad.sum())
    df = df[~bad]
    if n_nan or n_bad:
        print(f"WARNING: removed {n_nan} missing and {n_bad} out-of-range rows")
    if len(df) < 200:
        print("ERROR: fewer than one full cycle of data, file rejected")
        sys.exit(1)
    return df

def rms(v):           return np.sqrt(np.mean(v**2))
def peak(v):          return np.max(np.abs(v))
def frequency(v, fs):
    n = len(v); spec = np.abs(np.fft.rfft(v - v.mean()))
    return np.fft.rfftfreq(n, 1/fs)[np.argmax(spec)]
def thd(v, fs, f0):
    n = len(v); spec = np.abs(np.fft.rfft(v*np.hanning(n)))
    freqs = np.fft.rfftfreq(n, 1/fs)
    def amp(f): return spec[np.argmin(np.abs(freqs-f))]
    harm = np.sqrt(sum(amp(k*f0)**2 for k in range(2, 11)))
    return 100*harm/amp(f0)

if __name__ == "__main__":
    cfg = configparser.ConfigParser(); cfg.read("config/limits.conf")
    L = cfg["limits"]; fs = float(L["sample_rate"])
    df = load(sys.argv[1]); v = df["voltage_V"].values
    f0 = frequency(v, fs)
    r, p, t = rms(v), peak(v), thd(v, fs, f0)
    vn, tol = float(L["nominal_vrms"]), float(L["vrms_tolerance_pct"])
    print(f"RMS={r:.1f} V  Peak={p:.1f} V  f={f0:.2f} Hz  THD={t:.1f}%")
    if abs(r-vn)/vn*100 > tol:                      print("ALERT: voltage out of limit")
    if abs(f0-float(L["nominal_freq"])) > float(L["freq_tolerance_hz"]): print("ALERT: frequency deviation")
    if t > float(L["thd_limit_pct"]):               print("ALERT: THD above limit")
# Analysis module: RMS, peak, frequency, THD
