from fastapi import APIRouter, HTTPException, Query
from typing import List, Dict, Optional
from datetime import datetime, timedelta
from app.core.fmp_client import fmp_client

router = APIRouter()

@router.get("/stocks/{symbol}", response_model=Dict)
async def get_stock(symbol: str):
    """Get stock information"""
    try:
        quote = await fmp_client.get_stock_quote(symbol)
        if not quote:
            raise HTTPException(
                status_code=404, 
                detail="Stock not found or API endpoint not available in your subscription"
            )
        return quote
    except Exception as e:
        error_detail = str(e)
        if "403" in error_detail:
            error_detail = "API access forbidden. Please check your FMP API key and subscription."
        raise HTTPException(status_code=500, detail=error_detail)

@router.get("/forex/{from_currency}/{to_currency}", response_model=Dict)
async def get_forex_rate(from_currency: str, to_currency: str):
    """Get forex rate"""
    try:
        rate = await fmp_client.get_forex_rates(from_currency, to_currency)
        if not rate:
            raise HTTPException(
                status_code=404, 
                detail="Currency pair not found or API endpoint not available in your subscription"
            )
        return rate
    except Exception as e:
        error_detail = str(e)
        if "403" in error_detail:
            error_detail = "API access forbidden. Please check your FMP API key and subscription."
        raise HTTPException(status_code=500, detail=error_detail)

@router.get("/news", response_model=List[Dict])
async def get_news(limit: int = Query(10, ge=1, le=50)):
    """Get market news"""
    try:
        news = await fmp_client.get_market_news(limit=limit)
        if not news:
            return []
        return news
    except Exception as e:
        error_detail = str(e)
        if "403" in error_detail:
            error_detail = "API access forbidden. Please check your FMP API key and subscription."
        raise HTTPException(status_code=500, detail=error_detail)

@router.get("/calendar", response_model=List[Dict])
async def get_calendar(
    from_date: Optional[str] = None,
    to_date: Optional[str] = None
):
    """Get economic calendar events"""
    try:
        if not from_date or not to_date:
            today = datetime.utcnow().date()
            from_date = from_date or today.strftime("%Y-%m-%d")
            to_date = to_date or (today + timedelta(days=30)).strftime("%Y-%m-%d")
        
        events = await fmp_client.get_economic_calendar(from_date, to_date)
        if not events:
            return []
        return events
    except Exception as e:
        error_detail = str(e)
        if "403" in error_detail:
            error_detail = "API access forbidden. Please check your FMP API key and subscription."
        raise HTTPException(status_code=500, detail=error_detail)