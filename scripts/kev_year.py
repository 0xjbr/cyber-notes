"""Count what CISA added to its Known Exploited Vulnerabilities catalog in one year.

    python scripts/kev_year.py 2026
    python scripts/kev_year.py 2026 catalog.json     # use a saved copy
"""

import datetime as dt
import json
import sys
import urllib.request
from collections import Counter
from pathlib import Path

SOURCE = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
AI_TOOLS = ("litellm", "langflow", "mlflow", "gpustack", "monai label")


def days_to_fix(entry):
    return (dt.date.fromisoformat(entry["dueDate"]) - dt.date.fromisoformat(entry["dateAdded"])).days


def is_ai_tool(entry):
    product = entry["product"].lower()
    return product == "ray" or any(name in product for name in AI_TOOLS)


def main():
    year = sys.argv[1] if len(sys.argv) > 1 else str(dt.date.today().year)
    if len(sys.argv) > 2:
        text = Path(sys.argv[2]).read_text(encoding="utf-8")
    else:
        with urllib.request.urlopen(SOURCE, timeout=60) as response:
            text = response.read().decode("utf-8")
    catalog = json.loads(text)
    entries = [x for x in catalog["vulnerabilities"] if x["dateAdded"].startswith(year)]
    if not entries:
        sys.exit(f"No entries for {year}.")
    gaps = sorted(days_to_fix(x) for x in entries)
    print(f"Catalog {catalog['catalogVersion']}: {len(entries)} entries added in {year}")
    print(f"Middle deadline: {gaps[len(gaps) // 2]} days")
    print(f"Vendors: {len({x['vendorProject'] for x in entries})}")
    print(f"AI tools: {sum(map(is_ai_tool, entries))}")
    print(f"CVE numbers from 2012 or earlier: {sum(int(x['cveID'][4:8]) <= 2012 for x in entries)}")
    print(f"Forensic triage asked for: {sum(x.get('forensicTriage') == 'Yes' for x in entries)}\n")
    print("Month     Added  3 days or less")
    for month in sorted({x["dateAdded"][:7] for x in entries}):
        group = [x for x in entries if x["dateAdded"].startswith(month)]
        print(f"{month}  {len(group):6}  {sum(days_to_fix(x) <= 3 for x in group):14}")
    print("\nTop vendors: " + ", ".join(f"{name} {count}" for name, count in Counter(x["vendorProject"] for x in entries).most_common(12)))


if __name__ == "__main__":
    main()
