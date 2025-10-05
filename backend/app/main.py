from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer
from typing import List, Optional
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import routers
from app.api.v1.endpoints import news, calendar, indicators, markets, auth

# Initialize FastAPI app
app = FastAPI(
    title="Trading Economics API",
    description="Backend API for Trading Economics Dashboard",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)

# CORS middleware configuration
origins = [
    os.getenv("FRONTEND_URL", "http://localhost:3000"),
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(news.router, prefix="/api/tradingeconomics/news", tags=["News"])
app.include_router(calendar.router, prefix="/api/tradingeconomics/calendar", tags=["Calendar"])
app.include_router(indicators.router, prefix="/api/tradingeconomics/indicators", tags=["Indicators"])
app.include_router(markets.router, prefix="/api/tradingeconomics/markets", tags=["Markets"])

# Health check endpoint
@app.get("/api/health")
async def health_check():
    return {"status": "ok", "message": "Trading Economics API is running"}

# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "Welcome to Trading Economics API",
        "docs": "/api/docs",
        "version": "1.0.0"
    }

# Error handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail},
    )

# Start the application
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
