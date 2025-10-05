from datetime import datetime
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field, HttpUrl

class NewsArticleBase(BaseModel):
    """Base model for news articles"""
    id: str = Field(..., description="Unique identifier for the article")
    title: str = Field(..., description="Title of the article")
    date: datetime = Field(..., description="Publication date of the article")
    description: Optional[str] = Field(None, description="Short description or excerpt")
    url: Optional[HttpUrl] = Field(None, description="URL to the full article")
    country: Optional[str] = Field(None, description="Country code related to the article")
    category: Optional[str] = Field(None, description="Category of the article")
    symbol: Optional[str] = Field(None, description="Related financial instrument symbol")
    importance: Optional[int] = Field(None, description="Importance level (1-3)")

class NewsArticle(NewsArticleBase):
    """Complete news article model"""
    content: Optional[str] = Field(None, description="Full content of the article")
    image_url: Optional[HttpUrl] = Field(None, description="URL to the article's image")
    related: Optional[List[Dict[str, Any]]] = Field(None, description="Related articles or data")
    source: Optional[str] = Field(None, description="Source of the article")
    author: Optional[str] = Field(None, description="Author of the article")
    tags: Optional[List[str]] = Field(None, description="Tags associated with the article")

class NewsResponse(BaseModel):
    """Response model for news listing"""
    success: bool = Field(..., description="Indicates if the request was successful")
    data: List[NewsArticleBase] = Field(..., description="List of news articles")
    count: int = Field(..., description="Total number of articles returned")
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "data": [
                    {
                        "id": "12345",
                        "title": "US GDP Grows by 2.3% in Q2 2023",
                        "date": "2023-07-28T14:30:00Z",
                        "description": "The US economy grew at an annualized rate of 2.3% in Q2 2023...",
                        "url": "https://example.com/news/us-gdp-q2-2023",
                        "country": "US",
                        "category": "economic",
                        "importance": 3
                    }
                ],
                "count": 1
            }
        }

class NewsCategory(BaseModel):
    """Model for news categories"""
    id: str = Field(..., description="Category identifier")
    name: str = Field(..., description="Display name of the category")
    description: Optional[str] = Field(None, description="Description of the category")

class NewsSource(BaseModel):
    """Model for news sources"""
    id: str = Field(..., description="Source identifier")
    name: str = Field(..., description="Name of the news source")
    url: Optional[HttpUrl] = Field(None, description="URL of the source's website")
    country: Optional[str] = Field(None, description="Country code of the source")
    language: Optional[str] = Field(None, description="Language of the source")
    category: Optional[str] = Field(None, description="Primary category of the source")
