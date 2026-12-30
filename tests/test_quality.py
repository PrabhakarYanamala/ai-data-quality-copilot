import pandas as pd
from src.profiler import profile
from src.anomaly import detect
from src.ai_checks import suggest_checks

def sample():
    return pd.DataFrame({"id": range(100), "amount": [10.0]*99 + [10000.0],
                         "status": ["ok"]*100})

def test_profile_rows():
    assert profile(sample())["rows"] == 100

def test_outlier_detected():
    issues = [f["issue"] for f in detect(sample())]
    assert "outliers" in issues

def test_checks_suggested():
    assert len(suggest_checks(profile(sample()))) > 0
