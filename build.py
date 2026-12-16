"""Build a standalone offline dashboard from the bundled TidyTuesday CSV."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

def split(value):
    return list(dict.fromkeys(part.strip() for part in value.split(",") if part.strip()))

def added_year(value):
    value = value.strip()
    return int(value[-4:]) if value[-4:].isdigit() else None

def main():
    with (HERE / "netflix_titles.csv").open(encoding="utf-8-sig", newline="") as source:
        rows = [
            [r["title"], r["type"], int(r["release_year"]), added_year(r["date_added"]),
             split(r["country"]), split(r["listed_in"]), r["rating"].strip()]
            for r in csv.DictReader(source)
        ]
    payload = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    template = (HERE / "dashboard.template.html").read_text(encoding="utf-8")
    (HERE / "dashboard.html").write_text(template.replace("{{DATA}}", payload), encoding="utf-8")
    print(f"Built dashboard.html with {len(rows):,} records.")

if __name__ == "__main__":
    main()
