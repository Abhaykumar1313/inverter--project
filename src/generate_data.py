import numpy as np, pandas as pd, os

fs = 10000          # samples/sec
dur = 2.0           # seconds (10 cycles at 50 Hz)
t = np.arange(0, dur, 1/fs)

cases = {
    "normal":    dict(vpk=325, f=50.0, h3=0.02, h5=0.01, load=500),
    "boundary":  dict(vpk=325*1.10, f=50.5, h3=0.04, h5=0.03, load=1000),
    "overvolt":  dict(vpk=325*1.25, f=50.0, h3=0.03, h5=0.02, load=1500),
    "undervolt": dict(vpk=325*0.75, f=50.0, h3=0.03, h5=0.02, load=1500),
    "distorted": dict(vpk=325, f=50.0, h3=0.15, h5=0.10, load=2000),
    "freq_dev":  dict(vpk=325, f=52.0, h3=0.02, h5=0.01, load=800),
}

os.makedirs("data/raw", exist_ok=True)
rng = np.random.default_rng(1)
for name, p in cases.items():
    v = p["vpk"] * (np.sin(2*np.pi*p["f"]*t)
        + p["h3"]*np.sin(2*np.pi*3*p["f"]*t)
        + p["h5"]*np.sin(2*np.pi*5*p["f"]*t))
    v += rng.normal(0, 1.0, len(t))                 # noise
    i = (p["load"]/230) * np.sin(2*np.pi*p["f"]*t) * 1.414
    df = pd.DataFrame({"time_s": t, "voltage_V": v, "current_A": i,
                       "load_W": p["load"]})
    df.to_csv(f"data/raw/inverter_{name}.csv", index=False)
print("done")
