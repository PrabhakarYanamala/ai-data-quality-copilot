"""Statistical anomaly detection: z-score outliers and null spikes."""
import pandas as pd

def detect(df: pd.DataFrame, z_thresh: float = 3.0, null_thresh: float = 0.05) -> list:
    findings = []
    for c in df.columns:
        s = df[c]
        if s.isna().mean() > null_thresh:
            findings.append({"column": c, "issue": "null_spike",
                             "detail": f"{s.isna().mean():.1%} nulls (threshold {null_thresh:.0%})"})
        if pd.api.types.is_numeric_dtype(s) and s.std() > 0:
            z = (s - s.mean()).abs() / s.std()
            n = int((z > z_thresh).sum())
            if n:
                findings.append({"column": c, "issue": "outliers",
                                 "detail": f"{n} rows beyond {z_thresh} std devs"})
    return findings
