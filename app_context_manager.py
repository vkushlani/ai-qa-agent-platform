import json

from langchain_core.messages import SystemMessage, HumanMessage


def resolve_context(question, chat_history, llm):

    if not chat_history:
        return question

    recent_history = chat_history[-10:]

    history_text = "\n".join(
        f"{msg.get('role', '')}: {msg.get('content', '')}"
        for msg in recent_history
        if isinstance(msg, dict)
    )

    prompt = """
You are a conversation context resolver.

Rewrite the latest user question into a standalone question.

Rules:

1. Prioritize the most recent relevant subject.
2. Resolve pronouns such as he, she, it and they.
3. Respect explicit changes in conversation topic.
4. Respect explicit references to earlier subjects.
5. Keep standalone questions unchanged.
6. Do not introduce unrelated information.
7. If the reference is unclear, return the original question.
8. Do not answer the question.

Return only the standalone question.
"""

    conversation = json.dumps({
        "conversation_history": history_text,
        "latest_question": question
    }, ensure_ascii=False)

    response = llm.invoke([
        SystemMessage(content=prompt),
        HumanMessage(content=conversation)
    ])

    return response.content.strip() or question