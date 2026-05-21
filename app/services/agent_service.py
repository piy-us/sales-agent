from langchain_core.messages import (
    HumanMessage,
    AIMessage,
)

from app.agents.sales_agent import build_sales_agent


class AgentService:

    def __init__(self):
        # Store the factory function; we build a fresh agent
        # per-call so concurrent requests don't share state.
        self._build = build_sales_agent

    async def generate_response(
        self,
        user_query: str,
        conversation_history: list,
        rag_context: str,
    ) -> str:

        # Build a fresh agent for each invocation.
        # create_agent is lightweight (no network calls at build
        # time) so this is safe and eliminates shared-state races.
        agent = self._build()

        messages = []

        # Conversation history
        for msg in conversation_history:
            if msg["role"] == "user":
                messages.append(
                    HumanMessage(content=msg["content"])
                )
            elif msg["role"] == "assistant":
                messages.append(
                    AIMessage(content=msg["content"])
                )

        # RAG context prepended to the current user query
        # (NOT as a mid-list SystemMessage — that confuses the LLM).
        if rag_context:
            current_content = (
                f"Relevant knowledge retrieved:\n\n"
                f"{rag_context}\n\n"
                f"User question: {user_query}"
            )
        else:
            current_content = user_query

        messages.append(HumanMessage(content=current_content))

        result = await agent.ainvoke({"messages": messages})

        final_message = result["messages"][-1]

        # Handle structured content blocks (e.g. Gemini-style lists)
        if isinstance(final_message.content, list):
            return "\n".join(
                block["text"]
                for block in final_message.content
                if isinstance(block, dict)
                and block.get("type") == "text"
            )

        return str(final_message.content)
