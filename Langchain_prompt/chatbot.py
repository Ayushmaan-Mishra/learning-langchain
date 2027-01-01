from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite",
    temperature=0.2,
    max_tokens=150,
)

chat_history = [
    SystemMessage(
        content=(
            "You are a helpful AI assistant. Answer directly and concisely, "
            "usually in 1-3 sentences."
        )
    )
]

while True:
    user_input = input("You: ").strip()
    if user_input.lower() == "exit":
        break

    chat_history.append(HumanMessage(content=user_input))
    response = model.invoke(chat_history)
    chat_history.append(AIMessage(content=response.content))
    print("AI:", response.content) 

print(chat_history)