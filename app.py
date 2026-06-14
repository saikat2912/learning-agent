import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph
from agent_state import AgentState
from node import explain_topic
from node import create_quiz

builder = StateGraph(AgentState)

builder.add_node(
    "explain",
    explain_topic
)

builder.add_node(
    "quiz",
    create_quiz
)

builder.set_entry_point("explain")

builder.add_edge(
    "explain",
    "quiz"
)

builder.set_finish_point("quiz")

graph = builder.compile()



while True:
    question = input("\nAsk: ")

    if question.lower() in ["quit", "exit"]:
        break

    result = graph.invoke({
        "question": question
    })

    print("\n=== Explanation ===")
    print(result["explanation"])

    print("\n=== Quiz ===")
    print(result["quiz"])
