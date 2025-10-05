from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import logging
import requests
import os
from newsapi import NewsApiClient

router = APIRouter()
logger = logging.getLogger(__name__)

class NewsArticle(BaseModel):
    source: str
    title: str
    description: Optional[str] = None
    url: str
    published_at: str
    content: Optional[str] = None
    image_url: Optional[str] = None
    category: Optional[str] = None

@router.get("/", response_model=List[NewsArticle])
async def get_market_news(
    category: Optional[str] = "business",
    q: Optional[str] = "forex OR currency OR trading",
    page_size: int = 10,
    page: int = 1
):
    """
    Get market news from NewsAPI
    """
    try:
        # Initialize NewsAPI client
        newsapi = NewsApiClient(api_key=os.getenv('NEWS_API_KEY'))
        
        # Get top headlines
        response = newsapi.get_everything(
            q=q,
            language='en',
            sort_by='relevancy',
            page=page,
            page_size=page_size
        )
        
        # Format the response
        articles = []
        for article in response.get('articles', [])[:page_size]:
            articles.append(NewsArticle(
                source=article.get('source', {}).get('name', 'Unknown'),
                title=article.get('title', ''),
                description=article.get('description'),
                url=article.get('url', ''),
                published_at=article.get('publishedAt', ''),
                content=article.get('content'),
                image_url=article.get('urlToImage'),
                category=category
            ))
            
        return articles
        
    except Exception as e:
        logger.error(f"Error fetching market news: {str(e)}")
        raise HTTPException(
            status_code=500, 
            detail=f"Failed to fetch market news: {str(e)}"
        )
