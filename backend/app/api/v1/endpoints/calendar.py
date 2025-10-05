from datetime import datetime, timedelta
from typing import List, Optional, Dict, Any
from fastapi import APIRouter, Depends, HTTPException, status, Query

from app.core.tradingeconomics import trading_economics
from app.core.security import get_current_user
from app.schemas.calendar import CalendarEvent, CalendarResponse

router = APIRouter()

@router.get("", response_model=CalendarResponse)
async def get_economic_calendar(
    countries: Optional[str] = Query(
        None, 
        description="Comma-separated list of country codes to filter by"
    ),
    indicators: Optional[str] = Query(
        None, 
        description="Comma-separated list of indicators to filter by"
    ),
    importance: Optional[int] = Query(
        None, 
        description="Filter by importance level (1-3)",
        ge=1,
        le=3
    ),
    start_date: Optional[str] = Query(
        None, 
        description="Start date (YYYY-MM-DD), defaults to today"
    ),
    end_date: Optional[str] = Query(
        None, 
        description=(
            "End date (YYYY-MM-DD), defaults to start_date + 30 days "
            "if start_date is provided, or today + 30 days otherwise"
        )
    ),
    current_user: str = Depends(get_current_user)
):
    """
    Get economic calendar events with optional filtering.
    """
    try:
        # Set default date range if not provided
        if not start_date and not end_date:
            start_date = datetime.utcnow().strftime("%Y-%m-%d")
            end_date = (datetime.utcnow() + timedelta(days=30)).strftime("%Y-%m-%d")
        elif start_date and not end_date:
            end_date = (datetime.strptime(start_date, "%Y-%m-%d") + timedelta(days=30)).strftime("%Y-%m-%d")
        
        # Convert comma-separated strings to lists
        country_list = countries.split(",") if countries else None
        indicator_list = indicators.split(",") if indicators else None
        
        # Get calendar data
        calendar_data = trading_economics.get_calendar(
            countries=country_list,
            indicators=indicator_list,
            importance=importance,
            start_date=start_date,
            end_date=end_date
        )
        
        return {
            "success": True,
            "data": calendar_data,
            "count": len(calendar_data),
            "start_date": start_date,
            "end_date": end_date
        }
        
    except ValueError as ve:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid date format or parameter: {str(ve)}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching calendar data: {str(e)}"
        )

@router.get("/importances", response_model=List[Dict[str, Any]])
async def get_importance_levels(
    current_user: str = Depends(get_current_user)
):
    """
    Get available importance levels for calendar events.
    """
    return [
        {"level": 1, "name": "Low", "description": "Low market impact"},
        {"level": 2, "name": "Medium", "description": "Moderate market impact"},
        {"level": 3, "name": "High", "description": "High market impact"}
    ]

@router.get("/countries", response_model=List[Dict[str, str]])
async def get_calendar_countries(
    current_user: str = Depends(get_current_user)
):
    """
    Get a list of available countries for calendar filtering.
    """
    # This would typically come from a database or configuration
    return [
        {"code": "us", "name": "United States"},
        {"code": "uk", "name": "United Kingdom"},
        {"code": "eu", "name": "European Union"},
        {"code": "jp", "name": "Japan"},
        {"code": "ca", "name": "Canada"},
        {"code": "au", "name": "Australia"},
        {"code": "nz", "name": "New Zealand"},
        {"code": "ch", "name": "Switzerland"},
        {"code": "cn", "name": "China"},
        {"code": "de", "name": "Germany"},
        {"code": "fr", "name": "France"},
        {"code": "it", "name": "Italy"},
        {"code": "es", "name": "Spain"},
    ]

@router.get("/indicators", response_model=List[Dict[str, str]])
async def get_calendar_indicators(
    current_user: str = Depends(get_current_user)
):
    """
    Get a list of available economic indicators for calendar filtering.
    """
    # This would typically come from a database or configuration
    return [
        {"id": "gdp", "name": "GDP"},
        {"id": "cpi", "name": "Consumer Price Index (CPI)"},
        {"id": "unemployment", "name": "Unemployment Rate"},
        {"id": "interest-rate", "name": "Interest Rate"},
        {"id": "retail-sales", "name": "Retail Sales"},
        {"id": "manufacturing-pmi", "name": "Manufacturing PMI"},
        {"id": "services-pmi", "name": "Services PMI"},
        {"id": "consumer-confidence", "name": "Consumer Confidence"},
        {"id": "business-confidence", "name": "Business Confidence"},
        {"id": "inflation-rate", "name": "Inflation Rate"},
        {"id": "balance-of-trade", "name": "Balance of Trade"},
        {"id": "current-account", "name": "Current Account"}
    ]
