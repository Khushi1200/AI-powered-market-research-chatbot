import os
from datetime import datetime
from bson import ObjectId
from fastapi import APIRouter, HTTPException
from openai import OpenAI
from dotenv import load_dotenv

from database import conversations_collection, messages_collection
from models.schemas import MessageIn

load_dotenv()

router = APIRouter(prefix="/api/chat", tags=["chat"])

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = (
    "You are a market research assistant. Help the user analyze market trends, "
    "competitor positioning, customer sentiment, and industry insights. "
    "Give concise, structured, data-driven answers."
)


@router.post("/message")
async def send_message(payload: MessageIn):
    """
    Handles an incoming user message:
    1. Creates a new conversation if conversation_id not provided
    2. Stores the user message
    3. Calls OpenAI API for a response
    4. Stores and returns the assistant's response
    """
    conversation_id = payload.conversation_id

    # Create a new conversation if this is the first message
    if not conversation_id:
        new_convo = {
            "title": payload.content[:60],
            "category": payload.category,
            "created_at": datetime.utcnow(),
        }
        result = await conversations_collection.insert_one(new_convo)
        conversation_id = str(result.inserted_id)
    else:
        convo = await conversations_collection.find_one({"_id": ObjectId(conversation_id)})
        if not convo:
            raise HTTPException(status_code=404, detail="Conversation not found")

    # Store user message
    await messages_collection.insert_one({
        "conversation_id": conversation_id,
        "role": "user",
        "content": payload.content,
        "timestamp": datetime.utcnow(),
    })

    # Fetch conversation history for context (last 10 messages)
    history_cursor = messages_collection.find(
        {"conversation_id": conversation_id}
    ).sort("timestamp", 1).limit(10)
    history = await history_cursor.to_list(length=10)

    chat_messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for msg in history:
        chat_messages.append({"role": msg["role"], "content": msg["content"]})

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=chat_messages,
            temperature=0.7,
        )
        assistant_reply = response.choices[0].message.content
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"OpenAI API error: {str(e)}")

    # Store assistant message
    await messages_collection.insert_one({
        "conversation_id": conversation_id,
        "role": "assistant",
        "content": assistant_reply,
        "timestamp": datetime.utcnow(),
    })

    return {
        "conversation_id": conversation_id,
        "reply": assistant_reply,
    }


@router.get("/history/{conversation_id}")
async def get_history(conversation_id: str):
    cursor = messages_collection.find(
        {"conversation_id": conversation_id}
    ).sort("timestamp", 1)
    messages = await cursor.to_list(length=200)

    for m in messages:
        m["_id"] = str(m["_id"])

    return messages
