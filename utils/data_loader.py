import json
from pathlib import Path

TEST_DATA_DIR = Path(__file__).resolve().parent.parent / "test_data"


def load_json(filename: str) -> dict:
    path = TEST_DATA_DIR / filename
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
