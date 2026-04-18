# News API Pipeline

A complete API pipeline that ingests news, processes them with basic NLP techniques (sentiment analysis and keyword extraction), and provides a robust FastAPI interface to query analytics.

## Architecture

```mermaid
graph LR
    A[News API] --> B[Ingestion Background Task]
    B --> C[(Raw Mongodb Collection)]
    B --> D[Processing Logic]
    D --> E[(Processed Mongodb Collection)]
    E --> F[FastAPI Analytics Endpoints]
```

## Features
- Scalable **FastAPI** backend incorporating Pydantic schemas.
- Advanced features: **Background tasks** (for non-blocking ingestion) and simple dict-based **caching** for top trends.
- **MongoDB Aggregation** pipelines for analytics.
- Integrated **Pagination** and detailed **Error Handling**.

## Endpoints
1. `POST /ingest` : Fetch news from News API and process them in the background.
2. `GET /trends?days=7` : Fetch trending keywords.
3. `GET /insights` : View sentiment breakdown.
4. `GET /search?q=query` : Search stored articles with pagination.
5. `GET /analytics/summary` : Consolidated overview of sentiment and time series.

## Setup Steps

1. Install requirements
```bash
pip install -r requirements.txt
```

2. Environment Variables (`.env`)
```env
MONGO_URI=your_mongo_db_uri
NEWS_API_KEY=your_news_api_key
```

3. Run Server
```bash
uvicorn app.main:app --host 0.0.0.0 --port 10000
```
This is directly compatible with Render deployment.

## Sample JSON output for `/search?q=market`
```json
{
  "data": [
    {
      "title": "Stock market hits new highs",
      "content": "...",
      "category": "business",
      "url": "https://...",
      "published_at": "2023-11-01T10:00:00Z",
      "source": "TechCrunch",
      "keywords": ["stock", "market", "hits", "new", "highs"],
      "sentiment": "positive",
      "trend_score": 7.5,
      "processed_at": "2023-11-01T10:15:00Z"
    }
  ],
  "page": 1,
  "limit": 10,
  "total": 1
}
```
