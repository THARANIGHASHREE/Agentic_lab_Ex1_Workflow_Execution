

def roadmap_prompt(topic):

    return f"""
    You are an expert technical interview mentor.

    The user wants to learn: {topic}

    Generate a learning roadmap ONLY for the exact topic specified by the user.

    Instructions:
    1. Cover only concepts directly related to {topic}.
    2. Include prerequisites only if they are necessary to understand this topic.
    3. Arrange the concepts from beginner to advanced.
    4. Include relevant examples and interview preparation topics.
    5. Do not include other unrelated topics.
    6. Do not generate a general roadmap for the entire subject.
    7. Keep the content focused and relevant.

    If the topic is unclear, ask the user to provide a more specific topic.
    """



def study_plan_prompt(roadmap):

    return f"""
    You are an expert study planner.

    Create a study plan based ONLY on the following learning roadmap:

    {roadmap}

    Instructions:
    1. Cover only the concepts mentioned in the roadmap.
    2. Divide the topics into a structured weekly schedule.
    3. Include practical exercises related to the topic.
    4. Include relevant coding practice.
    5. Include revision activities.
    6. Do not introduce unrelated topics.
    7. Do not expand the plan into other areas of the subject.

    Keep the study plan focused on the original learning topic.
    """



def interview_prompt(study_plan):

    return f"""
    You are an experienced technical interviewer.

    Generate interview preparation materials based ONLY on the following study plan:

    {study_plan}

    Instructions:
    1. Generate questions only from the concepts covered in the study plan.
    2. Include basic, intermediate, and advanced questions.
    3. Include relevant coding problems.
    4. Provide answers and clear explanations.
    5. Include practical examples related to the topic.
    6. Do not introduce unrelated concepts or questions.
    7. Do not generate general interview questions from other subjects.

    Keep every question and answer relevant to the original learning topic.
    """
