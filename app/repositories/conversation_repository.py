import uuid
from datetime import datetime, timezone

from app.database.cosmos import cosmos_db


class ConversationRepository:

    async def save_message(
        self,
        conversation_id: str,
        user_id: str,
        role: str,
        content: str,
    ):
        item = {
            "id": str(uuid.uuid4()),
            "conversationId": conversation_id,
            "userId": user_id,
            "role": role,
            "content": content,
            # Use timezone-aware UTC (utcnow() is deprecated)
            "createdAt": (
                datetime.now(timezone.utc).isoformat()
            ),
        }
        await cosmos_db.container.create_item(item)

    async def get_messages(
        self,
        conversation_id: str,
        limit: int = 20,
    ) -> list:
        # Cosmos SQL does NOT support parameterised TOP (@limit).
        # Use OFFSET / LIMIT instead, which does accept parameters.
        query = """
        SELECT *
        FROM c
        WHERE c.conversationId = @conversationId
        ORDER BY c.createdAt ASC
        OFFSET 0 LIMIT @limit
        """
        parameters = [
            {"name": "@conversationId", "value": conversation_id},
            {"name": "@limit", "value": limit},
        ]

        items = cosmos_db.container.query_items(
            query=query,
            parameters=parameters,
            partition_key=conversation_id,
        )

        results = []
        async for item in items:
            results.append(item)

        return results

    async def delete_messages(
        self,
        conversation_id: str,
    ):
        """Delete all messages for a conversation (used by clear_history)."""
        query = """
        SELECT c.id
        FROM c
        WHERE c.conversationId = @conversationId
        """
        parameters = [
            {"name": "@conversationId", "value": conversation_id},
        ]

        items = cosmos_db.container.query_items(
            query=query,
            parameters=parameters,
            partition_key=conversation_id,
        )

        async for item in items:
            await cosmos_db.container.delete_item(
                item=item["id"],
                partition_key=conversation_id,
            )
