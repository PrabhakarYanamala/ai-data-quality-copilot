"""CLI: python -m src.main data/sample_orders.csv"""
import sys, json
import pandas as pd
from src.profiler import profile
from src.anomaly import detect
from src.ai_checks import suggest_checks, explain

def main(path: str):
    df = pd.read_csv(path)
    prof = profile(df)
    print("=== PROFILE ==="); print(json.dumps(prof, indent=2))
    findings = detect(df)
    print("\n=== ANOMALIES ==="); print(explain(findings))
    print("\n=== AI-SUGGESTED CHECKS ===")
    for c in suggest_checks(prof):
        print(f"- {c['column']}: {c['check']} ({c['reason']})")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data/sample_orders.csv")
