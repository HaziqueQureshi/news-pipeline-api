from pydantic import BaseModel
from typing import List, Optional

class Article(BaseModel):
    title: str
    content: Optional[str] = None
    category: str
    url: str
    published_at: str
    source: str

class ProcessedArticle(Article):
    keywords: List[str]
    sentiment: str
    trend_score: float

class PaginatedResponse(BaseModel):
    data: list
    page: int
    limit: int
    total: int
