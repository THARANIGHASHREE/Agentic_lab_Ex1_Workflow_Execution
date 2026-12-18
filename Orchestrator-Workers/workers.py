from llm import ask_gemini


def execute_task(task):

    task_name = task["task_name"]
    description = task["description"]

    prompt = f"""
    You are a specialised AI worker.

    Your assigned task is:

    {task_name}

    Instructions:

    {description}

    Complete only your assigned task.
    Provide a clear and detailed result.
    """

    result = ask_gemini(prompt)

    return {
        "task_name": task_name,
        "result": result
    }