from datetime import datetime, timedelta
from fastapi import APIRouter

from database import conversations_collection, messages_collection

router = APIRouter(prefix="/api/analytics", tags=["analytics"])


@router.get("/summary")
async def get_analytics_summary():
    """
    Aggregates data for the analytics dashboard:
    - total conversations & messages
    - category-wise breakdown of queries
    - daily query volume trend (last 7 days)
    """
    total_conversations = await conversations_collection.count_documents({})
    total_messages = await messages_collection.count_documents({})

    # Category breakdown using MongoDB aggregation pipeline
    category_pipeline = [
        {"$group": {"_id": "$category", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
    ]
    category_cursor = conversations_collection.aggregate(category_pipeline)
    category_breakdown = [
        {"category": doc["_id"] or "general", "count": doc["count"]}
        async for doc in category_cursor
    ]

    # Daily trend for the last 7 days
    seven_days_ago = datetime.utcnow() - timedelta(days=7)
    daily_pipeline = [
        {"$match": {"timestamp": {"$gte": seven_days_ago}, "role": "user"}},
        {
            "$group": {
                "_id": {
                    "$dateToString": {"format": "%Y-%m-%d", "date": "$timestamp"}
                },
                "count": {"$sum": 1},
            }
        },
        {"$sort": {"_id": 1}},
    ]
    daily_cursor = messages_collection.aggregate(daily_pipeline)
    daily_query_trend = [
        {"date": doc["_id"], "count": doc["count"]}
        async for doc in daily_cursor
    ]

    return {
        "total_conversations": total_conversations,
        "total_messages": total_messages,
        "category_breakdown": category_breakdown,
        "daily_query_trend": daily_query_trend,
    }
