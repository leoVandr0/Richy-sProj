from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
import logging
from services.cstrength import calculate_strength
from datetime import datetime

router = APIRouter()
logger = logging.getLogger(__name__)

class CurrencyStrength(BaseModel):
    currency: str
    strength: float  # 0-100 scale
    change: float  # Percentage change from previous
    last_updated: str
    timeframe: str

@router.get("/", response_model=List[CurrencyStrength])
async def get_currency_strength(
    timeframe: str = "1h",  # 1h, 4h, 1d, 1w
    currencies: str = "USD,EUR,GBP,JPY,AUD,CAD,CHF,NZD"
):
    """
    Get currency strength metrics for major currency pairs
    """
    try:
        # Get currency strength data from the service
        strength_data = calculate_strength(timeframe=timeframe, currencies=currencies.split(','))
        
        # Format the response
        result = []
        for currency, data in strength_data.items():
            result.append(CurrencyStrength(
                currency=currency,
                strength=data.get('strength', 50),  # Default to neutral 50 if not available
                change=data.get('change', 0),  # Default to 0% change if not available
                last_updated=datetime.utcnow().isoformat(),
                timeframe=timeframe
            ))
            
        return result
        
    except Exception as e:
        logger.error(f"Error calculating currency strength: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
