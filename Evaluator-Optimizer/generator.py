from llm import ask_gemini


def generate_response(topic):

    prompt = f"""
    You are an expert technical tutor.

    Generate a clear and detailed explanation for:

    {topic}

    Instructions:
    1. Explain the concepts clearly.
    2. Include relevant examples.
    3. Use simple language.
    4. Keep the content focused on the requested topic.
    """

    return ask_gemini(prompt)


def improve_response(topic, previous_response, feedback):

    prompt = f"""
    You are an expert content optimizer.

    Original topic:
    {topic}

    Previous response:
    {previous_response}

    Evaluator feedback:
    {feedback}

    Improve the previous response using the evaluator's feedback.

    Instructions:
    1. Correct any errors.
    2. Address all identified weaknesses.
    3. Improve clarity and accuracy.
    4. Include missing relevant details.
    5. Do not introduce unrelated topics.

    Return only the improved response.
    """

    return ask_gemini(prompt)