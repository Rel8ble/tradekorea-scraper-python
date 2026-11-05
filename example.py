"""Export Korean suppliers from tradeKorea to CSV and rank offers by order size.

Usage:
  python example.py --term ramen --term cosmetics --max 30
  python example.py --from-json sample-output.json
"""
import argparse
import csv
import json
import os
import sys

COLUMNS = ["productName", "supplierName", "businessType", "yearEstablished", "priceMin",
           "priceMax", "currency", "priceUnit", "moq", "moqUnit", "hsCode", "productUrl"]


def fetch(args):
    from apify_client import ApifyClient

    client = ApifyClient(os.environ.get("APIFY_TOKEN", "<YOUR_APIFY_TOKEN>"))
    run = client.actor("rel8ble/tradekorea-scraper").call(run_input={
        "searchTerms": args.term,
        "maxResultsPerSearch": args.max,
        "onlyWithPrice": True,
    })
    return list(client.dataset(run["defaultDatasetId"]).iterate_items())


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    p.add_argument("--term", action="append", default=[], help="English product keyword, repeatable")
    p.add_argument("--max", type=int, default=30)
    p.add_argument("--from-json", help="read saved results instead of calling the actor")
    args = p.parse_args()

    if args.from_json:
        with open(args.from_json, encoding="utf-8") as f:
            rows = json.load(f)
    else:
        if not args.term:
            p.error("give --term or --from-json")
        rows = fetch(args)

    with open("tradekorea_offers.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, COLUMNS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} offers -> tradekorea_offers.csv")

    # Rough size of the smallest order: lowest unit price x MOQ.
    priced = [r for r in rows if r.get("priceMin") and r.get("moq")]
    priced.sort(key=lambda r: r["priceMin"] * r["moq"])
    print(f"\nSmallest opening orders ({len(priced)} priced offers):")
    for r in priced[:10]:
        total = r["priceMin"] * r["moq"]
        print(f"  {r.get('currency')} {total:>10,.0f}  {r['moq']} {r.get('moqUnit')}  "
              f"{r['supplierName']} ({r.get('businessType')}): {r['productName']}")


if __name__ == "__main__":
    main()
