
from llm import ask_gemini


def explanation_handler(user_input):

    prompt = f"""
    You are a technical tutor.

    Explain the following request clearly:

    {user_input}

    Include relevant concepts and examples.
    Focus only on the requested topic.
    """

    return ask_gemini(prompt)



def coding_handler(user_input):

    prompt = f"""
    You are a coding practice mentor.

    Based on the user's request:

    {user_input}

    Generate relevant coding problems.

    Include:
    1. Problem statement.
    2. Example input and output.
    3. Explanation.
    4. Python solution.

    Focus only on the requested topic.
    """

    return ask_gemini(prompt)



def interview_handler(user_input):

    prompt = f"""
    You are a technical interviewer.

    Based on the user's request:

    {user_input}

    Generate relevant interview questions and answers.

    Include basic, intermediate and advanced questions.
    Explain the answers clearly.
    Focus only on the requested topic.
    """

    return ask_gemini(prompt)



def study_plan_handler(user_input):

    prompt = f"""
    You are an expert study planner.

    Create a study plan based on:

    {user_input}

    Include:
    1. Weekly schedule.
    2. Topics to cover.
    3. Practical exercises.
    4. Revision activities.

    Focus only on the requested topic.
    """

    return ask_gemini(prompt)
