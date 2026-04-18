from fastapi import APIRouter, BackgroundTasks, HTTPException
from app.services.fetcher import fetch_news
from app.services.processor import process_articles
from app.db.mongodb import get_db

router = APIRouter()

def fetch_and_process_task(category="business", country="us"):
    db = get_db()
    
    # Fetch raw data
    try:
        raw_articles = fetch_news(category, country)
        if not raw_articles:
            return
            
        # Store raw data
        db.raw_data.insert_many([{"data": art, "category": category} for art in raw_articles])
        
        # Process data
        processed = process_articles(raw_articles, category)
        if processed:
            db.processed_data.insert_many(processed)
    except Exception as e:
        print(f"Error in background task: {str(e)}")

@router.post("/ingest")
async def ingest_data(background_tasks: BackgroundTasks, category: str = "business", country: str = "us"):
    background_tasks.add_task(fetch_and_process_task, category, country)
    return {"message": "Ingestion started in the background", "category": category}
