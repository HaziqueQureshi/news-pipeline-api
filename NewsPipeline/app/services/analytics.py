from app.db.mongodb import get_db

def get_trending_keywords():
    db = get_db()
    pipeline = [
        {"$unwind": "$keywords"},
        {"$group": {"_id": "$keywords", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 10}
    ]
    return list(db.processed_data.aggregate(pipeline))

def get_sentiment_breakdown():
    db = get_db()
    pipeline = [
        {"$group": {"_id": "$sentiment", "count": {"$sum": 1}}}
    ]
    return list(db.processed_data.aggregate(pipeline))

def get_time_series():
    db = get_db()
    pipeline = [
        {
            "$group": {
                "_id": {"$substr": ["$published_at", 0, 10]},
                "count": {"$sum": 1}
            }
        },
        {"$sort": {"_id": 1}}
    ]
    return list(db.processed_data.aggregate(pipeline))
