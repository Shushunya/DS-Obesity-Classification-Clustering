from pathlib import Path

# DATA


PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"
RAW_DF = DATA_DIR / "ObesityDataSet_raw_and_data_sinthetic.csv"


# CONFIGURATION
TARGET_VAR = "NObeyesdad"
