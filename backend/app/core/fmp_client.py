# app/core/fmp_client.py
import os
import httpx
from typing import Dict, List, Optional, Any
from app.core.config import settings

class FMPClient:
    BASE_URL = "https://financialmodelingprep.com/api/v3"
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or settings.FMP_API_KEY
        self.client = httpx.AsyncClient()
    
    async def _make_request(self, endpoint: str, params: Dict = None) -> Any:
        """Make a request to the FMP API"""
        if params is None:
            params = {}
        
        params['apikey'] = self.api_key
        url = f"{self.BASE_URL}/{endpoint.lstrip('/')}"
        
        try:
            response = await self.client.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as e:
            raise Exception(f"HTTP error: {e.response.status_code} - {e.response.text}")
        except Exception as e:
            raise Exception(f"Request failed: {str(e)}")
    
    async def get_stock_quote(self, symbol: str) -> Dict:
        """Get stock quote"""
        endpoint = f"quote/{symbol.upper()}"
        data = await self._make_request(endpoint)
        return data[0] if data else None
    
    async def get_forex_rates(self, from_currency: str, to_currency: str) -> Dict:
        """Get forex rate between two currencies"""
        endpoint = f"fx/{from_currency.upper()}"
        data = await self._make_request(endpoint)
        if data:
            for rate in data:
                if rate['ticker'].endswith(to_currency.upper()):
                    return rate
        return None
    
    async def get_market_news(self, limit: int = 10) -> List[Dict]:
        """Get market news"""
        endpoint = "stock_news"
        params = {"limit": limit}
        return await self._make_request(endpoint, params)
    
    async def get_economic_calendar(self, from_date: str, to_date: str) -> List[Dict]:
        """Get economic calendar events"""
        endpoint = "economic_calendar"
        params = {
            "from": from_date,
            "to": to_date
        }
        return await self._make_request(endpoint, params)
    
    async def close(self):
        """Close the HTTP client"""
        await self.client.aclose()

# Create a global instance of the client
fmp_client = FMPClient()