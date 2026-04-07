from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage
from langgraph.graph import StateGraph
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatOpenAI(temperature=0)

class ChatState(dict):
    pass

def chatbot_node(state):
    messages = state["messages"]
    response = llm.invoke(messages)
    return {"messages": messages + [response]}

graph = StateGraph(ChatState)

graph.add_node("chatbot", chatbot_node)

graph.set_entry_point("chatbot")
graph.set_finish_point("chatbot")

app = graph.compile()

messages = []

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break

    messages.append(HumanMessage(content=user_input))

    result = app.invoke({"messages": messages})

    messages = result["messages"]

    print("Bot:", messages[-1].content)