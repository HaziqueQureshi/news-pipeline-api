from fastapi import APIRouter
from app.services.analytics import get_sentiment_breakdown, get_time_series

router = APIRouter()

@router.get("/insights")
async def get_insights():
    sentiment = get_sentiment_breakdown()
    return {"sentiment_breakdown": sentiment}

@router.get("/analytics/summary")
async def get_summary():
    sentiment = get_sentiment_breakdown()
    time_series = get_time_series()
    
    return {
        "sentiment_overview": sentiment,
        "articles_over_time": time_series,
        "total_processed": sum(item["count"] for item in sentiment) if sentiment else 0
    }
