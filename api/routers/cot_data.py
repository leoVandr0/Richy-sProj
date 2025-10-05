from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
import logging
from services.econ import get_cot

router = APIRouter()
logger = logging.getLogger(__name__)

class COTData(BaseModel):
    symbol: str
    date: str
    open_interest: int
    non_commercial_long: int
    non_commercial_short: int
    commercial_long: int
    commercial_short: int
    non_reportable_long: int
    non_reportable_short: int
    net_position: int
    net_position_change: int
    net_position_pct: float

@router.get("/", response_model=List[COTData])
async def get_cot_data(
    symbol: str = "EUR",  # Default to Euro
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    limit: int = 10
):
    """
    Get Commitments of Traders (COT) data
    """
    try:
        # Set default date range if not provided
        if not end_date:
            end_date = datetime.utcnow().strftime("%Y-%m-%d")
        if not start_date:
            start_date = (datetime.utcnow() - timedelta(days=90)).strftime("%Y-%m-%d")
            
        # Get COT data from the econ service
        cot_data = get_cot(symbol=symbol, start_date=start_date, end_date=end_date)
        
        # Format the response
        result = []
        for entry in cot_data.get('data', [])[:limit]:
            result.append(COTData(
                symbol=symbol,
                date=entry.get('date', ''),
                open_interest=entry.get('open_interest', 0),
                non_commercial_long=entry.get('non_commercial_long', 0),
                non_commercial_short=entry.get('non_commercial_short', 0),
                commercial_long=entry.get('commercial_long', 0),
                commercial_short=entry.get('commercial_short', 0),
                non_reportable_long=entry.get('non_reportable_long', 0),
                non_reportable_short=entry.get('non_reportable_short', 0),
                net_position=entry.get('net_position', 0),
                net_position_change=entry.get('net_position_change', 0),
                net_position_pct=entry.get('net_position_pct', 0.0)
            ))
            
        return result
        
    except Exception as e:
        logger.error(f"Error fetching COT data: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
