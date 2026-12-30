"""Dataset profiling: schema, nulls, cardinality, numeric stats."""
import pandas as pd

def profile(df: pd.DataFrame) -> dict:
    cols = {}
    for c in df.columns:
        s = df[c]
        info = {"dtype": str(s.dtype), "null_rate": round(float(s.isna().mean()), 4),
                "cardinality": int(s.nunique(dropna=True))}
        if pd.api.types.is_numeric_dtype(s):
            info.update({"min": float(s.min()), "max": float(s.max()),
                         "mean": round(float(s.mean()), 2), "std": round(float(s.std()), 2)})
        cols[c] = info
    return {"rows": len(df), "columns": cols}
