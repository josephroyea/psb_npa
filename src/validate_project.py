from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "psb_npa_recovery.csv")
records = df.to_dict(orient="records")
template = (ROOT / "dashboard.html").read_text(encoding="utf-8")
# The delivered dashboard already embeds the data for offline use.
# This script validates the canonical CSV and confirms all five banks exist.
required = {"bank", "gnpa_mar_2026_cr", "recovery_fy2025_26_cr"}
assert required.issubset(df.columns)
assert len(df) == 5
assert df["bank"].nunique() == 5
assert "NPA Recovery Management" in template
print("Validation passed: 5 banks, required fields, offline dashboard present.")
