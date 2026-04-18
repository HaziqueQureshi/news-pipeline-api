from fastapi import APIRouter, Query, HTTPException
from app.db.mongodb import get_db

router = APIRouter()

@router.get("/search")
async def search_articles(
    q: str = Query(..., description="Search query"),
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100)
):
    db = get_db()
    skip = (page - 1) * limit
    
    query = {
        "$or": [
            {"title": {"$regex": q, "$options": "i"}},
            {"keywords": {"$in": [q.lower()]}}
        ]
    }
    
    cursor = db.processed_data.find(query, {"_id": 0}).skip(skip).limit(limit)
    results = list(cursor)
    
    if not results and page == 1:
        raise HTTPException(status_code=404, detail="No data found")
        
    total = db.processed_data.count_documents(query)
    
    return {
        "data": results,
        "page": page,
        "limit": limit,
        "total": total
    }
