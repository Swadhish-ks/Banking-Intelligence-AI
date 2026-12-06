
from pathlib import Path
import pandas as pd

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = BASE_DIR / "datasets" / "creditcard.csv"


def load_transactions():

    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATASET_PATH}"
        )

    df = pd.read_csv(DATASET_PATH)

    required_columns = {"Amount", "Time", "Class"}

    if not required_columns.issubset(df.columns):
        raise ValueError(
            "Dataset must contain Amount, Time and Class columns."
        )

    return df
