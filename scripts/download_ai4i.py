"""Download the UCI AI4I CSV into data/raw.

This helper uses only the Python standard library so the dataset can be fetched
before project dependencies are installed.
"""

from __future__ import annotations

import zipfile
from pathlib import Path
from urllib.request import urlretrieve


DATA_URL = (
    "https://archive.ics.uci.edu/static/public/601/"
    "ai4i+2020+predictive+maintenance+dataset.zip"
)
OUTPUT_DIR = Path("data/raw")
OUTPUT_CSV = OUTPUT_DIR / "ai4i2020.csv"
ZIP_PATH = OUTPUT_DIR / "ai4i.zip"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    if OUTPUT_CSV.exists():
        print(f"Dataset already exists: {OUTPUT_CSV}")
        return

    print(f"Downloading {DATA_URL}")
    urlretrieve(DATA_URL, ZIP_PATH)

    with zipfile.ZipFile(ZIP_PATH) as archive:
        archive.extract("ai4i2020.csv", OUTPUT_DIR)

    ZIP_PATH.unlink(missing_ok=True)
    print(f"Saved dataset to {OUTPUT_CSV}")


if __name__ == "__main__":
    main()

