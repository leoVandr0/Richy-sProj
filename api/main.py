# Import API routers
from api.routers import signals, economic_events, currency_strength, market_news, cot_data, bot_analysis

# Include routers
app.include_router(signals.router, prefix="/api/strategy-signals", tags=["Strategy Signals"])
app.include_router(economic_events.router, prefix="/api/economic-events", tags=["Economic Events"])
app.include_router(currency_strength.router, prefix="/api/currency-strength", tags=["Currency Strength"])
app.include_router(market_news.router, prefix="/api/market-news", tags=["Market News"])
app.include_router(cot_data.router, prefix="/api/cot", tags=["COT Data"])
app.include_router(bot_analysis.router, prefix="/api/bot", tags=["Bot Analysis"])
