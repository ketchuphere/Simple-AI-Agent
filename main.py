from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, BaseMessage
from dotenv import load_dotenv

load_dotenv()

# Initialize LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",  # current model
    temperature=0.7        # small randomness
)

# Conversation history
history: list[BaseMessage] = []

def ask_ai(question: str) -> AIMessage:
    """Send a question to the AI and get a response"""
    global history
    # Send user message + history
    messages = history + [HumanMessage(content=question)]
    response = llm.invoke(messages)  # returns AIMessage directly
    # Update history
    history += [HumanMessage(content=question), response]
    return response

# CLI loop
if __name__ == "__main__":
    print("="*50)
    print("Simple AI Agent - Ask me anything!")
    print("Type 'quit' or 'exit' to end")
    print("="*50)

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ['quit', 'exit', 'q', ""]:
            print("Goodbye!")
            break

        response = ask_ai(user_input)
        print("AI:", response.content)
