from bson import ObjectId
from fastapi import APIRouter, HTTPException

from database import conversations_collection, messages_collection

router = APIRouter(prefix="/api/conversations", tags=["conversations"])


@router.get("/")
async def list_conversations():
    """Returns all conversations with their message counts, most recent first."""
    cursor = conversations_collection.find().sort("created_at", -1)
    conversations = await cursor.to_list(length=100)

    result = []
    for convo in conversations:
        convo_id = str(convo["_id"])
        message_count = await messages_collection.count_documents(
            {"conversation_id": convo_id}
        )
        result.append({
            "id": convo_id,
            "title": convo["title"],
            "category": convo.get("category", "general"),
            "created_at": convo["created_at"],
            "message_count": message_count,
        })

    return result


@router.delete("/{conversation_id}")
async def delete_conversation(conversation_id: str):
    result = await conversations_collection.delete_one({"_id": ObjectId(conversation_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Conversation not found")

    await messages_collection.delete_many({"conversation_id": conversation_id})
    return {"message": "Conversation deleted"}
