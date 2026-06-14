from llm_state import llm 

def explain_topic(state):
    topic = state["question"]

    response = llm.invoke(
        f"Explain {topic} in simple terms."
    )

    state["explanation"] = response.content

    return state

def create_quiz(state):
    explanation = state["explanation"]

    response = llm.invoke(
        f"""
        Based on this explanation:

        {explanation}

        Generate 3 quiz questions.
        """
    )

    state["quiz"] = response.content

    return state
