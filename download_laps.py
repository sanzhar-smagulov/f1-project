"""Step 1: download the Abu Dhabi 2025 race laps from OpenF1 and save them to CSV."""
from pathlib import Path

import pandas as pd
import requests

SESSION_KEY = 9839  # Abu Dhabi 2025, race
BASE_URL = "https://api.openf1.org/v1"
DATA_DIR = Path(__file__).parent / "data"


def get_data(endpoint):
    """Ask OpenF1 for one kind of data and return it as a table (DataFrame)."""
    response = requests.get(
        f"{BASE_URL}/{endpoint}",
        params={"session_key": SESSION_KEY},
        timeout=30,
    )
    response.raise_for_status()  # stop with a clear error if the request failed
    return pd.DataFrame(response.json())


DATA_DIR.mkdir(exist_ok=True)

for name in ["laps", "drivers", "session_result", "stints"]:
    table = get_data(name)
    file_path = DATA_DIR / f"{name}.csv"
    table.to_csv(file_path, index=False)
    print(f"Saved {len(table)} rows to {file_path}")
