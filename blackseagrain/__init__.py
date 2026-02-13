"""
BlackSeaGrain API Python Client

Real-time grain & fertilizer prices from Ukraine's Black Sea region.
https://blackseagrain.io
"""

import urllib.request
import urllib.parse
import json


class BlackSeaGrainError(Exception):
    """API error"""
    pass


class Client:
    """BlackSeaGrain.io API client.
    
    Usage:
        from blackseagrain import Client
        
        client = Client(api_key="demo")
        
        # Get all prices
        prices = client.get_prices()
        
        # Filter by crop
        corn = client.get_prices(crop="Corn")
        
        # Fertilizer prices
        ferts = client.get_fertilizers(product="Urea")
        
        # Freight rates
        freight = client.get_freight(oblast="Kyiv")
        
        # Trading margins
        margins = client.get_margins(crop="Sunflower")
    """
    
    BASE_URL = "https://blackseagrain.io/api"
    
    def __init__(self, api_key: str = "demo"):
        """Initialize client.
        
        Args:
            api_key: API key. Use 'demo' for free tier (100 req/hr, current day only).
                     Get a Pro key at https://blackseagrain.io/#pricing
        """
        self.api_key = api_key
    
    def _request(self, endpoint: str, params: dict = None) -> dict:
        """Make API request."""
        params = params or {}
        params["api_key"] = self.api_key
        
        # Remove None values
        params = {k: v for k, v in params.items() if v is not None}
        
        url = f"{self.BASE_URL}/{endpoint}"
        if params:
            url += "?" + urllib.parse.urlencode(params)
        
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "blackseagrain-python/1.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="replace")
            raise BlackSeaGrainError(f"HTTP {e.code}: {body}")
        except Exception as e:
            raise BlackSeaGrainError(f"Request failed: {e}")
        
        if data.get("error"):
            raise BlackSeaGrainError(data["error"])
        
        return data
    
    def get_prices(self, crop=None, location=None, type=None, currency=None, 
                   cat=None, limit=None, offset=None) -> dict:
        """Get grain & fertilizer prices.
        
        Args:
            crop: Filter by commodity (partial match): Corn, Wheat, Sunflower, Soy, Barley
            location: Filter by location: Odesa, Yuzhne, Chornomorsk
            type: Location type: PORT, FACTORY, INLAND
            currency: Filter: uah or usd
            cat: Category: grain or fertilizer
            limit: Max results
            offset: Skip N results (pagination)
            
        Returns:
            dict with 'prices' list and metadata
        """
        return self._request("prices", {
            "crop": crop, "location": location, "type": type,
            "currency": currency, "cat": cat, "limit": limit, "offset": offset
        })
    
    def get_fertilizers(self, product=None, location=None, producer=None,
                        limit=None, offset=None) -> dict:
        """Get fertilizer prices.
        
        Args:
            product: Filter by product: Ammonium Nitrate, Urea, DAP, NPK, MAP, UAN
            location: Filter by location
            producer: Filter by producer: Agropolychim, SOCAR, OSTCHEM
            limit: Max results
            offset: Skip N results
            
        Returns:
            dict with 'prices' list and metadata
        """
        return self._request("fertilizers", {
            "product": product, "location": location, "producer": producer,
            "limit": limit, "offset": offset
        })
    
    def get_freight(self, oblast=None, destination=None, crop=None) -> dict:
        """Get inland freight rates.
        
        Args:
            oblast: Filter by origin: Kyiv, Poltava, Vinnytsia
            destination: Filter by port: Yuzhne, Odesa, Chornomorsk
            crop: Filter by crop: Corn, Wheat, General
            
        Returns:
            dict with freight data and oblast summary
        """
        return self._request("freight", {
            "oblast": oblast, "destination": destination, "crop": crop
        })
    
    def get_margins(self, crop=None) -> dict:
        """Get trading margin analysis.
        
        Margin = port price - inland price - freight cost.
        Positive margin = profitable to buy inland and ship to port.
        
        Args:
            crop: Filter by commodity: Corn, Sunflower, Soy
            
        Returns:
            dict with margin calculations per crop
        """
        return self._request("margins", {"crop": crop})
    
    def get_commodities(self) -> dict:
        """List all available commodities."""
        return self._request("commodities")
    
    def get_locations(self) -> dict:
        """List all locations with types (PORT/FACTORY/INLAND)."""
        return self._request("locations")
