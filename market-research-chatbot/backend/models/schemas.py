from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class MessageIn(BaseModel):
    conversation_id: Optional[str] = None
    content: str
    category: Optional[str] = "general"  # e.g. 'competitor_analysis', 'trends', 'general'


class MessageOut(BaseModel):
    role: str  # 'user' or 'assistant'
    content: str
    timestamp: datetime


class ConversationOut(BaseModel):
    id: str
    title: str
    category: str
    created_at: datetime
    message_count: int


class AnalyticsSummary(BaseModel):
    total_conversations: int
    total_messages: int
    category_breakdown: List[dict]
    daily_query_trend: List[dict]
