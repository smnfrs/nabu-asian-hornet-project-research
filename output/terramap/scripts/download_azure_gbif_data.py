"""Download the Germany GBIF CSV snapshots used by the Terramap builders."""
from __future__ import annotations

from pathlib import Path
from urllib.request import urlretrieve

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"

FILES = {
    "european_hornet_DE.csv": (
        "https://sthornetprodvsh.blob.core.windows.net/gbif-data/"
        "european_hornet_DE.csv"
    ),
    "asian_hornet_DE.csv": (
        "https://sthornetprodvsh.blob.core.windows.net/gbif-data/"
        "asian_hornet_DE.csv"
    ),
}


def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for filename, url in FILES.items():
        out = RAW_DIR / filename
        print(f"Downloading {url}")
        urlretrieve(url, out)
        print(f"Wrote {out} ({out.stat().st_size // 1024 // 1024} MB)")


if __name__ == "__main__":
    main()
