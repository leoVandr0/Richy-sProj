from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime
import logging
from services.smc import run_analysis
from alpha_vantage.forex import Forex
import os

router = APIRouter()
logger = logging.getLogger(__name__)

class SignalResponse(BaseModel):
    symbol: str
    action: str
    reason: str
    timestamp: str
    confidence: float
    indicators: Dict[str, Any]

@router.get("/", response_model=List[SignalResponse])
async def get_strategy_signals(symbol: str = "EUR/USD", interval: str = "5min"):
    """
    Get trading signals based on Smart Money Concepts analysis
    """
    try:
        # Get market data from Alpha Vantage
        av = Forex(key=os.getenv('ALPHA_VANTAGE_API_KEY'))
        data, _ = av.get_currency_exchange_rate(
            from_currency=symbol.split('/')[0],
            to_currency=symbol.split('/')[1]
        )
        
        # Run SMC analysis
        analysis_results = run_analysis(data)
        
        # Format response
        signals = []
        for signal in analysis_results.get('signals', []):
            signals.append(SignalResponse(
                symbol=symbol,
                action=signal.get('action', 'HOLD'),
                reason=signal.get('reason', 'No specific reason'),
                timestamp=datetime.utcnow().isoformat(),
                confidence=signal.get('confidence', 0.5),
                indicators=signal.get('indicators', {})
            ))
            
            # Log the signal to FXBot journal
            log_signal_to_journal({
                'symbol': symbol,
                'action': signal.get('action'),
                'reason': signal.get('reason'),
                'timestamp': datetime.utcnow().isoformat(),
                'confidence': signal.get('confidence', 0.5)
            })
            
        return signals
        
    except Exception as e:
        logger.error(f"Error generating strategy signals: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

def log_signal_to_journal(signal_data: Dict[str, Any]):
    """Log signal to FXBot journal"""
    try:
        from services.fxbot import log_trade
        log_trade({
            'type': 'signal',
            'data': signal_data,
            'created_at': datetime.utcnow().isoformat()
        })
    except Exception as e:
        logger.error(f"Failed to log signal to journal: {str(e)}")
