
from rich.console import Console
from rich.markdown import Markdown

from router import route_request

from handlers import (
    explanation_handler,
    coding_handler,
    interview_handler,
    study_plan_handler
)

console = Console()


user_input = input("\nWhat would you like help with? ")


print("\nAnalysing your request...")

category = route_request(user_input)

print(f"\nSelected Category: {category.upper()}")



if category == "explanation":

    print("\nGenerating Explanation...")
    result = explanation_handler(user_input)

elif category == "coding":

    print("\nGenerating Coding Practice...")
    result = coding_handler(user_input)

elif category == "interview":

    print("\nGenerating Interview Questions...")
    result = interview_handler(user_input)

elif category == "study_plan":

    print("\nGenerating Study Plan...")
    result = study_plan_handler(user_input)

else:

    result = "Sorry, I could not identify your request category."


print("\n========== GENERATED RESULT ==========")

console.print(Markdown(result))

print("\n========== COMPLETED ==========")
