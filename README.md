# BlackSeaGrain Python SDK

Python client for [BlackSeaGrain.io](https://blackseagrain.io) — real-time grain & fertilizer prices from Ukraine's Black Sea region.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Features

- **28 commodities**: Corn, Wheat, Sunflower, Soy, Barley, Rapeseed, and 20+ fertilizers
- **60+ locations**: Ports (Odesa, Chornomorsk, Yuzhne), factories, inland elevators
- **48× daily updates** from verified trading networks
- **Freight rates** across 20 Ukrainian oblasts
- **Trading margins**: Port price − inland price − freight = profit
- Zero dependencies (stdlib only)

## Install

```bash
pip install blackseagrain
```

Or just copy `blackseagrain/__init__.py` into your project.

## Quick Start

```python
from blackseagrain import Client

client = Client(api_key="demo")  # free tier: 100 req/hr

# All current prices
data = client.get_prices()
print(f"{data['total']} prices for {data['commodities']} commodities")

# Corn prices in USD
corn = client.get_prices(crop="Corn", currency="usd")
for p in corn["prices"]:
    print(f"{p['loc']}: ${p['usd']} ({p['terms']})")

# Sunflower port prices
sun = client.get_prices(crop="Sunflower", type="PORT")
for p in sun["prices"]:
    print(f"{p['loc']}: {p['uah']} UAH | {p['usd']} USD")
```

## API Endpoints

### Prices
```python
# All prices
client.get_prices()

# Filter by crop, location, type, currency
client.get_prices(crop="Wheat", type="PORT", currency="uah")

# Category filter (grain or fertilizer)
client.get_prices(cat="fertilizer")

# Pagination
client.get_prices(limit=10, offset=20)
```

### Fertilizers
```python
# All fertilizer prices
client.get_fertilizers()

# By product
client.get_fertilizers(product="Ammonium Nitrate")
client.get_fertilizers(product="Urea")
client.get_fertilizers(product="NPK")

# By producer
client.get_fertilizers(producer="Agropolychim")
```

### Freight Rates
```python
# All freight data
client.get_freight()

# From specific oblast
client.get_freight(oblast="Kyiv")

# To specific port
client.get_freight(destination="Yuzhne")
```

### Trading Margins
```python
# All margins (port price - inland price - freight)
client.get_margins()

# By crop
margins = client.get_margins(crop="Corn")
for crop in margins["crops"]:
    for p in crop["prices"]:
        if p["margin"] > 0:
            print(f"✅ {p['loc']}: +{p['margin']} UAH/t profit")
```

### Reference Data
```python
# List all commodities
client.get_commodities()

# List all locations with types
client.get_locations()
```

## Pricing

| Plan | Price | Includes |
|------|-------|----------|
| Free | $0 | 100 req/hr, current day |
| Pro | $499/mo | Unlimited, 30-day history, CSV |
| Enterprise | $1,900/mo | Streaming, white-label, SLA |

Get your API key at [blackseagrain.io](https://blackseagrain.io/#pricing)

## Data Coverage

- **Grains**: Corn, Wheat (Cl.2/3/4), Sunflower, Sunflower HO, Barley, Rapeseed, Soy (GMO & non-GMO), Peas, Millet, Flax, Sorghum
- **Fertilizers**: Ammonium Nitrate, Urea, NPK, DAP, MAP, UAN, Ammonium Sulfate, CAN, Potassium Chloride
- **Freight**: 20 oblasts → Black Sea ports, real logistics marketplace data
- **Margins**: Calculated profitability for buying inland and shipping to port

## Links

- **Website**: [blackseagrain.io](https://blackseagrain.io)
- **API Docs**: [blackseagrain.io/api/docs](https://blackseagrain.io/api/docs)
- **Kaggle Dataset**: [Ukraine Black Sea Grain Prices](https://www.kaggle.com/datasets/blackseagrain/ukraine-black-sea-grain-prices-sepnov-2025)
- **HuggingFace Dataset**: [BlackSeaGrain/ukraine-black-sea-grain-prices](https://huggingface.co/datasets/BlackSeaGrain/ukraine-black-sea-grain-prices)
- **Telegram**: [@BlackSeaGrain_io](https://t.me/BlackSeaGrain_io)

## License

MIT — use freely in your projects.
