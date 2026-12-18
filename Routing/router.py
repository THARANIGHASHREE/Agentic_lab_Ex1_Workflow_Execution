
from llm import ask_gemini

def route_request(user_input):

    prompt = f"""
    You are an intelligent request classifier.

    Analyse the user's request and classify it into exactly
    one of the following categories:

    1. explanation
    2. coding
    3. interview
    4. study_plan

    User Request: {user_input}

    Return ONLY the category name.
    Do not provide any explanation.
    """

    category = ask_gemini(prompt)

    return category.strip().lower()
