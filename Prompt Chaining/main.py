
from rich.console import Console
from rich.markdown import Markdown

from llm import ask_claude
from prompt import (
    roadmap_prompt,
    study_plan_prompt,
    interview_prompt 
)

console = Console()


topic = input("What do you want to learn for your interview? ")


print("\nGenerating Learning Roadmap...")

roadmap = ask_claude(roadmap_prompt(topic))

print("\n========== LEARNING ROADMAP ==========")
console.print(Markdown(roadmap))



print("\nGenerating Study Plan...")

study_plan = ask_claude(study_plan_prompt(roadmap))  

print("\n========== STUDY PLAN ==========")
console.print(Markdown(study_plan))



print("\nGenerating Interview Questions...")

interview_questions = ask_claude(
    interview_prompt(study_plan)
)

print("\n========== INTERVIEW QUESTIONS ==========")
console.print(Markdown(interview_questions))



print("\n========== PREPARATION COMPLETED ==========")
