"""Download the sample corpus: 32 Wikipedia articles on space exploration (CC BY-SA 4.0).

Articles change over time, so the downloaded files ARE the dataset snapshot: existing
files are never overwritten unless you pass --force, and each records its revision id.
Evaluation labels (Stage 4) depend on the text staying put.
"""
import argparse
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
API = "https://en.wikipedia.org/w/api.php"

TITLES = [
    "Sputnik 1", "Vostok 1", "Yuri Gagarin", "Neil Armstrong", "Apollo program",
    "Apollo 11", "Apollo 13", "Skylab", "Mir", "International Space Station",
    "Space Shuttle program", "Space Shuttle Challenger disaster",
    "Space Shuttle Columbia disaster", "Voyager program", "Voyager 1", "Voyager 2",
    "Pioneer 10", "Galileo (spacecraft)", "Cassini–Huygens", "New Horizons",
    "Juno (spacecraft)", "Rosetta (spacecraft)", "Parker Solar Probe",
    "Hubble Space Telescope", "James Webb Space Telescope", "Kepler space telescope",
    "Curiosity (rover)", "Perseverance (rover)", "Opportunity (rover)",
    "Chandrayaan-3", "Artemis program", "Falcon 9",
]


def slugify(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def fetch(title: str, attempts: int = 5) -> dict:
    params = {
        "action": "query", "format": "json", "formatversion": 2, "redirects": 1,
        "titles": title,
        "prop": "extracts|info",  # plain text of the article, plus its revision id
        "explaintext": 1, "exsectionformat": "wiki",  # keeps "== Heading ==" markers
        "inprop": "url",
    }
    request = urllib.request.Request(
        API + "?" + urllib.parse.urlencode(params),
        headers={"User-Agent": "rag-learning-project/0.1"},
    )
    for attempt in range(attempts):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.load(response)["query"]["pages"][0]
        except urllib.error.HTTPError as error:
            # 429 means "slow down"; anything else is a real failure.
            if error.code != 429 or attempt == attempts - 1:
                raise
            wait = int(error.headers.get("Retry-After") or 5 * (attempt + 1))
            print(f"  rate limited, waiting {wait}s")
            time.sleep(wait)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--force", action="store_true", help="re-download existing files")
    args = parser.parse_args()
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    for number, title in enumerate(TITLES, 1):
        path = RAW_DIR / f"{slugify(title)}.json"
        if path.exists() and not args.force:
            print(f"[{number:2}/{len(TITLES)}] have     {title}")
            continue
        page = fetch(title)
        if page.get("missing") or not page.get("extract"):
            raise SystemExit(f"No text returned for {title!r}")
        document = {
            "doc_id": slugify(title),
            "title": page["title"],
            "url": page["fullurl"],
            "revision_id": page["lastrevid"],
            "downloaded": date.today().isoformat(),
            "license": "CC BY-SA 4.0",
            "text": page["extract"],
        }
        path.write_text(json.dumps(document, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"[{number:2}/{len(TITLES)}] fetched  {title}  ({len(page['extract'].split()):,} words)")
        time.sleep(1)  # be polite to a free public API


if __name__ == "__main__":
    main()
