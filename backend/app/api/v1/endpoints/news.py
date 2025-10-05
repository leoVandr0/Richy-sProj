from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query

from app.core.tradingeconomics import trading_economics
from app.core.security import get_current_user
from app.schemas.news import NewsArticle, NewsResponse

router = APIRouter()

@router.get("", response_model=NewsResponse)
async def get_news(
    country: Optional[str] = Query(None, description="Filter by country code"),
    indicator: Optional[str] = Query(None, description="Filter by indicator"),
    start_date: Optional[str] = Query(None, description="Start date (YYYY-MM-DD)"),
    end_date: Optional[str] = Query(None, description="End date (YYYY-MM-DD)"),
    limit: int = Query(50, description="Number of results to return", ge=1, le=1000),
    current_user: str = Depends(get_current_user)
):
    """
    Get news articles with optional filtering.
    """
    try:
        news_data = trading_economics.get_news(
            country=country,
            indicator=indicator,
            start_date=start_date,
            end_date=end_date,
            limit=limit
        )
        return {
            "success": True,
            "data": news_data,
            "count": len(news_data)
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching news: {str(e)}"
        )

@router.get("/{article_id}", response_model=NewsArticle)
async def get_article(
    article_id: str,
    current_user: str = Depends(get_current_user)
):
    """
    Get a specific news article by ID.
    """
    try:
        article = trading_economics.get_article(article_id)
        if not article:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Article not found"
            )
        return article
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching article: {str(e)}"
        )

@router.get("/categories", response_model=List[str])
async def get_news_categories(
    current_user: str = Depends(get_current_user)
):
    """
    Get a list of available news categories.
    """
    # This would typically come from a database or configuration
    return [
        "all", "economic", "forex", "stocks", "commodities",
        "crypto", "politics", "elections", "trade", "central banks"
    ]

@router.get("/countries", response_model=List[dict])
async def get_news_countries(
    current_user: str = Depends(get_current_user)
):
    """
    Get a list of available countries for news filtering.
    """
    # This would typically come from a database or configuration
    return [
        {"code": "us", "name": "United States"},
        {"code": "uk", "name": "United Kingdom"},
        {"code": "eu", "name": "European Union"},
        {"code": "cn", "name": "China"},
        {"code": "jp", "name": "Japan"},
        {"code": "de", "name": "Germany"},
        {"code": "fr", "name": "France"},
        {"code": "it", "name": "Italy"},
        {"code": "ca", "name": "Canada"},
        {"code": "au", "name": "Australia"},
        # Add more countries as needed
    ]
