from rich.console import Console
from rich.markdown import Markdown

from generator import generate_response, improve_response
from evaluator import evaluate_response

console = Console()

MAX_ITERATIONS = 3



topic = input("\nEnter the topic you want to learn: ")



print("\nGenerating initial response...")

response = generate_response(topic)



for iteration in range(1, MAX_ITERATIONS + 1):

    print(f"\n========== EVALUATION {iteration} ==========")

    feedback = evaluate_response(topic, response)

    console.print(Markdown(feedback))

    
    if feedback.strip().upper().startswith("APPROVED"):

        print("\nResponse approved by evaluator.")
        break

    else:

        if iteration == MAX_ITERATIONS:

            print("\nMaximum iterations reached.")
            break

        print("\nOptimizer is improving the response...")

        response = improve_response(
            topic,
            response,
            feedback
        )



print("\n========== FINAL IMPROVED RESPONSE ==========")

console.print(Markdown(response))

print("\n========== COMPLETED ==========")