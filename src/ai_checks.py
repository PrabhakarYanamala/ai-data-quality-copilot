"""AI check generation. Uses OpenAI if OPENAI_API_KEY is set; otherwise
falls back to rule-based suggestions so the project runs anywhere."""
import os, json

def suggest_checks(profile: dict) -> list:
    if os.getenv("OPENAI_API_KEY"):
        try:
            from openai import OpenAI
            client = OpenAI()
            resp = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "system", "content": "You are a data quality engineer."},
                          {"role": "user", "content":
                           "Given this dataset profile, list 5 data quality checks as JSON list of "
                           f"{{'column','check','reason'}}:\n{json.dumps(profile)}"}],
                response_format={"type": "json_object"})
            return json.loads(resp.choices[0].message.content).get("checks", [])
        except Exception:
            pass  # fall through to rule-based
    checks = []
    for col, info in profile["columns"].items():
        if info["null_rate"] > 0:
            checks.append({"column": col, "check": "not_null",
                           "reason": f"{info['null_rate']:.1%} nulls observed"})
        if "min" in info:
            checks.append({"column": col, "check": f"range {info['min']}..{info['max']}",
                           "reason": "numeric bounds from profile"})
        if info["cardinality"] <= 10:
            checks.append({"column": col, "check": "accepted_values",
                           "reason": f"only {info['cardinality']} distinct values"})
    return checks[:8]

def explain(findings: list) -> str:
    if not findings:
        return "No data quality issues detected. Dataset looks healthy."
    lines = ["Data quality issues found:"]
    for f in findings:
        lines.append(f"- {f['column']}: {f['issue']} ({f['detail']}). "
                     "Suggested fix: validate upstream ingestion and add a check before publish.")
    return "\n".join(lines)
