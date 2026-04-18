from fastapi import FastAPI
from app.routes import ingest, trends, analytics, search

app = FastAPI(title="News API Pipeline", version="1.0.0")

app.include_router(ingest.router, tags=["Ingestion"])
app.include_router(trends.router, tags=["Trends"])
app.include_router(analytics.router, tags=["Analytics"])
app.include_router(search.router, tags=["Search"])

@app.get("/")
def root():
    return {"message": "Welcome to the News API Pipeline"}
