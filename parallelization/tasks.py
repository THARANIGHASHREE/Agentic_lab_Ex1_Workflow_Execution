
from llm import ask_gemini


def generate_theory(topic):

    prompt = f"""
    You are a technical subject expert.

    Generate important theory questions and explanations
    for the following topic:

    {topic}

    Include:
    1. Important concepts.
    2. Basic theory questions.
    3. Clear explanations.
    4. Relevant examples.

    Focus only on the given topic.
    """

    return ask_gemini(prompt)



def generate_coding(topic):

    prompt = f"""
    You are an expert coding mentor.

    Generate coding problems based on:

    {topic}

    Include:
    1. Problem statements.
    2. Example inputs and outputs.
    3. Problem explanations.
    4. Python solutions.
    5. Time and space complexity.

    Focus only on the given topic.
    """

    return ask_gemini(prompt)



def generate_interview(topic):

    prompt = f"""
    You are an experienced technical interviewer.

    Generate interview questions based on:

    {topic}

    Include:
    1. Basic questions.
    2. Intermediate questions.
    3. Advanced questions.
    4. Answers with explanations.
    5. Practical interview scenarios.

    Focus only on the given topic.
    """

    return ask_gemini(prompt)
