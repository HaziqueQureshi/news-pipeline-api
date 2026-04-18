import requests
import os
from fastapi import HTTPException

NEWS_API_KEY = os.getenv("NEWS_API_KEY")
BASE_URL = "https://newsapi.org/v2/top-headlines"

def fetch_news(category="business", country="us"):
    if not NEWS_API_KEY or NEWS_API_KEY == "YOUR_API_KEY":
        print("Warning: News API Key missing or default, using dummy data for testing purposes.")
        # Return dummy data to ensure no crash if key is missing
        return [{
            "source": {"id": "reuters", "name": "Reuters"},
            "author": "John Doe",
            "title": "Global Markets Rally Amid Positive Economic Data",
            "description": "Stock markets around the world saw significant growth today.",
            "url": "https://example.com/news/1",
            "publishedAt": "2023-11-01T10:00:00Z",
            "content": "In an unexpected turn of events, global markets have rallied..."
        }]
        
    params = {
        "apiKey": NEWS_API_KEY,
        "category": category,
        "country": country,
        "pageSize": 100
    }
    
    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        return response.json().get("articles", [])
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Error fetching news: {str(e)}")
