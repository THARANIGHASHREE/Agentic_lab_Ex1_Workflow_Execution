from llm import ask_gemini


def evaluate_response(topic, response):

    prompt = f"""
    You are a strict quality evaluator.

    Original topic:
    {topic}

    Generated response:
    {response}

    Evaluate the response based on:

    1. Accuracy
    2. Clarity
    3. Completeness
    4. Relevance to the topic
    5. Quality of examples

    If the response meets all important criteria, return:

    APPROVED

    If the response needs improvement, return:

    NEEDS_IMPROVEMENT

    Feedback:
    Explain exactly what needs to be corrected or improved.

    Start your answer with either APPROVED or NEEDS_IMPROVEMENT.
    Provide concise feedback.
    """

    return ask_gemini(prompt)