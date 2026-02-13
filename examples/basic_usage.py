"""
BlackSeaGrain API — Usage Examples

Get your API key at https://blackseagrain.io/#pricing
Use 'demo' for free tier (100 req/hr, current day only).
"""

from blackseagrain import Client

client = Client(api_key="demo")

# ── 1. Get all current prices ──────────────────────────────
print("=== All Prices ===")
data = client.get_prices()
print(f"Date: {data['date']}")
print(f"Total: {data['total']} prices")
print(f"Commodities: {data['commodities']}")
print(f"Locations: {data['locations']}")
print()

# ── 2. Corn prices in USD ──────────────────────────────────
print("=== Corn (USD) ===")
corn = client.get_prices(crop="Corn", currency="usd")
for p in corn["prices"][:5]:
    print(f"  {p['loc']:20s} ${p['usd']:>6s}  {p['terms']}")
print()

# ── 3. Port prices only ───────────────────────────────────
print("=== Port Prices ===")
ports = client.get_prices(type="PORT", limit=10)
for p in ports["prices"]:
    price = p['uah'] if p['uah'] != '—' else p['usd']
    print(f"  {p['crop']:15s} {p['loc']:15s} {price}")
print()

# ── 4. Fertilizer prices ──────────────────────────────────
print("=== Fertilizers ===")
ferts = client.get_fertilizers()
print(f"Total: {ferts['total']} fertilizer prices")
for p in ferts["prices"][:5]:
    print(f"  {p['crop']:25s} {p['loc']:15s} {p['uah']} UAH")
print()

# ── 5. Freight rates ──────────────────────────────────────
print("=== Freight Rates ===")
freight = client.get_freight()
print(f"Overall avg: {freight['overall_avg_rate']} UAH/t")
for ob in freight["oblast_summary"][:5]:
    print(f"  {ob['oblast']:15s} {ob['avg_rate']:,} UAH/t ({ob['samples']} samples)")
print()

# ── 6. Trading margins ───────────────────────────────────
print("=== Trading Margins (Corn) ===")
margins = client.get_margins(crop="Corn")
for crop in margins["crops"]:
    print(f"Port ref: {crop['port_ref_uah']:,} UAH ({crop['port_ref_usd']} USD)")
    profitable = [p for p in crop["prices"] if p["margin"] and p["margin"] > 0]
    unprofitable = [p for p in crop["prices"] if p["margin"] and p["margin"] < 0]
    print(f"  Profitable routes: {len(profitable)}")
    print(f"  Unprofitable routes: {len(unprofitable)}")
    for p in sorted(profitable, key=lambda x: x["margin"], reverse=True)[:3]:
        print(f"    ✅ {p['loc']:20s} +{p['margin']:,} UAH/t")
