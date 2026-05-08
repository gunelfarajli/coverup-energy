import pandas as pd
import os

# 170 gCO2eq/kWh
UK_CI = 170.0

energy_dir = os.path.join(os.path.dirname(__file__), ".")

for filename in ["energy_breakdown.csv", "energy_breakdown_total.csv"]:
    path = os.path.join(energy_dir, filename)
    if not os.path.exists(path):
        continue

    df = pd.read_csv(path)

    kwh_cols = [c for c in df.columns if c.endswith("_kwh")]
    for kwh_col in kwh_cols:
        co2_col = kwh_col.replace("_kwh", "_co2_kg")
        if co2_col in df.columns:
            df = df.rename(columns={co2_col: co2_col.replace("_co2_kg", "_co2_g")})
            df[co2_col.replace("_co2_kg", "_co2_g")] = (df[kwh_col] * UK_CI).round(6)

    if 'overall_total_kwh' in df.columns and 'overall_co2_kg' in df.columns:
        df = df.rename(columns={'overall_co2_kg': 'overall_co2_g'})
        df['overall_co2_g'] = (df['overall_total_kwh'] * UK_CI).round(6)

    out_path = os.path.join(energy_dir, filename.replace(".csv", "_corrected.csv"))
    df.to_csv(out_path, index=False)
    print(f"Written: {out_path}")