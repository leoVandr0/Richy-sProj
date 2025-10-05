from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
import logging
from services.econ import get_calendar
import os

router = APIRouter()
logger = logging.getLogger(__name__)

class EconomicEvent(BaseModel):
    date: str
    country: str
    event: str
    actual: Optional[float] = None
    previous: Optional[float] = None
    forecast: Optional[float] = None
    impact: str = "Medium"  # High, Medium, Low
    currency: Optional[str] = None

@router.get("/", response_model=List[EconomicEvent])
async def get_economic_events(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    country: Optional[str] = None,
    impact: Optional[str] = None
):
    """
    Get economic calendar events
    """
    try:
        # Set default date range if not provided
        if not start_date:
            start_date = datetime.utcnow().strftime("%Y-%m-%d")
        if not end_date:
            end_date = (datetime.utcnow() + timedelta(days=7)).strftime("%Y-%m-%d")
            
        # Get calendar data from the econ service
        calendar_data = get_calendar()
        
        # Filter and format the response
        events = []
        for event in calendar_data.get('events', []):
            # Apply filters
            if country and event.get('country') != country:
                continue
            if impact and event.get('impact') != impact:
                continue
                
            events.append(EconomicEvent(
                date=event.get('date', ''),
                country=event.get('country', ''),
                event=event.get('event', ''),
                actual=event.get('actual'),
                previous=event.get('previous'),
                forecast=event.get('forecast'),
                impact=event.get('impact', 'Medium'),
                currency=event.get('currency')
            ))
            
        return events
        
    except Exception as e:
        logger.error(f"Error fetching economic events: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
