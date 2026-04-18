from datetime import datetime

positive_words = ["good", "growth", "profit", "surge", "up", "bull", "rally", "gain", "high", "success"]
negative_words = ["loss", "drop", "crash", "down", "bear", "fall", "low", "decline", "slow", "fail"]

def extract_keywords(text: str):
    if not text:
        return []
    words = text.lower().split()
    stop_words = {"the", "a", "an", "is", "and", "or", "in", "of", "to", "for", "with", "on", "at", "by", "from", "that", "this", "it"}
    keywords = [w for w in words if w.isalnum() and w not in stop_words]
    return keywords[:5]

def get_sentiment(text: str):
    if not text:
        return "neutral"
    text_lower = text.lower()
    if any(word in text_lower for word in positive_words):
        return "positive"
    elif any(word in text_lower for word in negative_words):
        return "negative"
    return "neutral"

def process_articles(raw_articles, category):
    processed = []
    
    for item in raw_articles:
        title = item.get("title", "") or ""
        content = item.get("content", "") or ""
        description = item.get("description", "") or ""
        text_to_analyze = title + " " + description + " " + content
        
        keywords = extract_keywords(text_to_analyze)
        sentiment = get_sentiment(text_to_analyze)
        
        # Simple trend score: frequency of keywords extracted * base weight
        trend_score = len(keywords) * 1.5 
        
        processed.append({
            "title": title,
            "content": content,
            "category": category,
            "url": item.get("url", ""),
            "published_at": item.get("publishedAt", ""),
            "source": item.get("source", {}).get("name", "Unknown"),
            "keywords": keywords,
            "sentiment": sentiment,
            "trend_score": trend_score,
            "processed_at": datetime.utcnow().isoformat()
        })
        
    return processed
