from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from app_context_manager import resolve_context

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0
)

chat_history = [
    {
        "role": "user",
        "content": "Who is Virat Kohli?"
    },
    {
        "role": "assistant",
        "content": "Virat Kohli is an Indian cricketer."
    },
    {
        "role": "user",
        "content": "Who is Sachin Tendulkar?"
    },
    {
        "role": "assistant",
        "content": "Sachin Tendulkar is a former Indian cricketer."
    }
]

question = "How many centuries does he have?"

resolved_question = resolve_context(
    question,
    chat_history,
    llm
)

print("Original Question:", question)
print("Resolved Question:", resolved_question)