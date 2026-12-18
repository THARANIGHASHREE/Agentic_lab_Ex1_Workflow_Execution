
from rich.console import Console
from rich.markdown import Markdown
from concurrent.futures import ThreadPoolExecutor

from tasks import (
    generate_theory,
    generate_coding,
    generate_interview
)

console = Console()



def get_result(future, task_name):

    try:
        return future.result()

    except Exception as e:
        print(f"\n{task_name} failed: {e}")
        return None



topic = input("\nEnter the topic for interview preparation: ")

print("\nStarting parallel execution...")


with ThreadPoolExecutor(max_workers=3) as executor:

    theory_future = executor.submit(generate_theory, topic)

    coding_future = executor.submit(generate_coding, topic)

    interview_future = executor.submit(generate_interview, topic)

    
    theory = get_result(theory_future, "Theory Generation")

    coding = get_result(coding_future, "Coding Generation")

    interview = get_result(interview_future, "Interview Generation")



if theory:
    print("\n========== THEORY QUESTIONS ==========")
    console.print(Markdown(theory))



if coding:
    print("\n========== CODING PROBLEMS ==========")
    console.print(Markdown(coding))



if interview:
    print("\n========== INTERVIEW QUESTIONS ==========")
    console.print(Markdown(interview))


print("\n========== PREPARATION COMPLETED ==========")
