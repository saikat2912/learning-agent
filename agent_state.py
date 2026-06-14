from typing import TypedDict

class AgentState(TypedDict):
    question: str
    explanation: str
    quiz: str