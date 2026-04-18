from fastapi import APIRouter
from app.services.analytics import get_trending_keywords

cache = {}

router = APIRouter()

@router.get("/trends")
async def get_trends(days: int = 7):
    # Using a simple cache dictionary to fulfill advanced feature requirement
    cache_key = f"trends_{days}"
    if cache_key in cache:
        return {"data": cache[cache_key], "cached": True}
        
    trends = get_trending_keywords()
    cache[cache_key] = trends
    
    return {"data": trends, "cached": False}
