from datetime import datetime
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field, validator, HttpUrl
from enum import Enum

class ImportanceLevel(int, Enum):
    """Importance level of a calendar event"""
    LOW = 1
    MEDIUM = 2
    HIGH = 3

class EventStatus(str, Enum):
    """Status of a calendar event"""
    SCHEDULED = "scheduled"
    CONFIRMED = "confirmed"
    REVISED = "revised"
    FINAL = "final"
    CANCELLED = "cancelled"

class CalendarEventBase(BaseModel):
    """Base model for calendar events"""
    id: str = Field(..., description="Unique identifier for the event")
    country: str = Field(..., description="Country code of the event")
    category: str = Field(..., description="Category of the event")
    event: str = Field(..., description="Name of the event")
    reference: Optional[str] = Field(None, description="Reference or ticker symbol")
    source: Optional[str] = Field(None, description="Source of the data")
    source_url: Optional[HttpUrl] = Field(None, description="URL to the source")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None
        }

class CalendarEvent(CalendarEventBase):
    """Complete calendar event model with all fields"""
    date: datetime = Field(..., description="Date and time of the event in UTC")
    importance: ImportanceLevel = Field(..., description="Importance level (1-3)")
    event_forecast: Optional[float] = Field(None, description="Forecasted value")
    event_previous: Optional[float] = Field(None, description="Previous value")
    event_actual: Optional[float] = Field(None, description="Actual released value")
    unit: Optional[str] = Field(None, description="Unit of measurement")
    currency: Optional[str] = Field(None, description="Currency code")
    status: EventStatus = Field(EventStatus.SCHEDULED, description="Status of the event")
    is_estimate: bool = Field(False, description="Whether the value is an estimate")
    last_update: Optional[datetime] = Field(None, description="Last update timestamp")
    
    @validator('event_forecast', 'event_previous', 'event_actual', pre=True)
    def parse_float_or_none(cls, v):
        if v is None or v == "" or v == " " or v == "N/A":
            return None
        try:
            return float(v)
        except (ValueError, TypeError):
            return None

class CalendarResponse(BaseModel):
    """Response model for calendar events listing"""
    success: bool = Field(..., description="Indicates if the request was successful")
    data: List[CalendarEvent] = Field(..., description="List of calendar events")
    count: int = Field(..., description="Total number of events returned")
    start_date: Optional[str] = Field(None, description="Start date of the query")
    end_date: Optional[str] = Field(None, description="End date of the query")
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "data": [
                    {
                        "id": "12345",
                        "country": "US",
                        "category": "Economic Indicators",
                        "event": "Non-Farm Payrolls",
                        "date": "2023-07-07T12:30:00Z",
                        "importance": 3,
                        "event_forecast": 200000,
                        "event_previous": 190000,
                        "event_actual": 205000,
                        "unit": "K",
                        "currency": "USD",
                        "status": "final",
                        "is_estimate": False,
                        "reference": "NFP",
                        "source": "Bureau of Labor Statistics"
                    }
                ],
                "count": 1,
                "start_date": "2023-07-01",
                "end_date": "2023-07-31"
            }
        }

class CountryInfo(BaseModel):
    """Model for country information"""
    code: str = Field(..., description="Country code (ISO 3166-1 alpha-2)")
    name: str = Field(..., description="Country name")
    region: Optional[str] = Field(None, description="Region name")
    currency: Optional[str] = Field(None, description="Currency code (ISO 4217)")
    
class IndicatorInfo(BaseModel):
    """Model for economic indicator information"""
    id: str = Field(..., description="Unique identifier for the indicator")
    name: str = Field(..., description="Name of the indicator")
    category: str = Field(..., description="Category of the indicator")
    description: Optional[str] = Field(None, description="Description of the indicator")
    unit: Optional[str] = Field(None, description="Unit of measurement")
    frequency: Optional[str] = Field(None, description="Release frequency")
    
class ImportanceLevelInfo(BaseModel):
    """Model for importance level information"""
    level: int = Field(..., description="Importance level (1-3)")
    name: str = Field(..., description="Name of the importance level")
    description: str = Field(..., description="Description of the impact level")
