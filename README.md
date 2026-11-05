# tradeKorea scraper in Python: export Korean suppliers, FOB prices and MOQ to CSV

tradeKorea scraper API example in Python and Node: get Korean export products, FOB prices, MOQ, HS codes and the suppliers behind them from tradeKorea.com through the [TradeKorea Scraper on Apify](https://apify.com/rel8ble/tradekorea-scraper).

I built this actor; it's a paid tool on Apify ($1.50 per 1,000 results, read from the Apify API on 2026-11-05). This repo is the free example code.

## Quick start

```bash
pip install -r requirements.txt
export APIFY_TOKEN=<YOUR_APIFY_TOKEN>
python example.py --term ramen --term cosmetics --max 30
```

This writes `tradekorea_offers.csv` and lists the smallest opening orders (unit price times MOQ). To try it for free on the saved rows:

```bash
python example.py --from-json sample-output.json
```

## Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("rel8ble/tradekorea-scraper").call(run_input={
    "searchTerms": ["ramen"],
    "maxResultsPerSearch": 30,
    "onlyWithPrice": True,
})
for offer in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(offer["supplierName"], offer.get("priceText"), offer.get("moqText"))
```

## Node

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });
const run = await client.actor('rel8ble/tradekorea-scraper').call({
    searchTerms: ['ramen'],
    maxResultsPerSearch: 30,
    onlyWithPrice: true,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.length);
```

## Input

| Field | What it does |
|---|---|
| `searchTerms` | English product keywords or tradeKorea URLs |
| `maxResultsPerSearch` | Products per keyword |
| `scrapeDetails` | Reads product pages for price, MOQ, specs and trade terms. Default on |
| `scrapeCompanyProfiles` | Reads supplier profiles. Default on |
| `uniqueSuppliers` | One row per supplier |
| `onlyWithPrice` | Keeps only products with a listed price |
| `maxPrice`, `maxMoq` | Upper limits on FOB unit price (USD) and MOQ |

## Output

`sample-output.json` holds real rows from one `ramen` search, cut down to the offers with a price and a MOQ, and to a set of columns. The full row has more, such as images, categories and the company profile. Many tradeKorea products have no listed price.

## Limits

- Prices are what suppliers list, in their own units, and many are negotiable. Check before relying on them.
- Unit price times MOQ in `example.py` is a rough opening-order size, not a quote.
- Person names are not collected.

## Price

$1.50 per 1,000 results, no start fee, read from the Apify API on 2026-11-05. Prices can change; the [store page](https://apify.com/rel8ble/tradekorea-scraper) has the current one.

Need a custom scraper or a ready dataset? Hire me on Fiverr: https://www.fiverr.com/rel8ble

MIT licensed. Not affiliated with tradeKorea or KITA.
