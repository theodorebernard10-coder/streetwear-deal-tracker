
import json
import os
import urllib.request
from pathlib import Path

FEED_URL = os.environ.get("OFFERS_FEED_URL", "").strip()
OUTPUT_FILE = Path("offers.json")


def main():
    if not FEED_URL:
        raise SystemExit(
            "OFFERS_FEED_URL n'est pas configure. "
            "Il faut une source de donnees autorisee."
        )

    request = urllib.request.Request(
        FEED_URL,
        headers={"Accept": "application/json"}
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.loads(response.read().decode("utf-8"))

    if isinstance(data, dict):
        data = data.get("offers", [])

    if not isinstance(data, list):
        raise SystemExit("La source doit renvoyer une liste JSON.")

    OUTPUT_FILE.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    print(f"{len(data)} annonces enregistrees.")


if __name__ == "__main__":
    main()
