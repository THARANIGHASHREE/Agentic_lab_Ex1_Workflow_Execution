
from rich.console import Console
from rich.markdown import Markdown
from concurrent.futures import ThreadPoolExecutor, as_completed

from orchestrator import create_tasks, combine_results
from workers import execute_task

console = Console()



topic = input("\nEnter your topic or request: ")



print("\nOrchestrator is analysing your request...")

tasks = create_tasks(topic)

print("\n========== TASKS CREATED BY ORCHESTRATOR ==========")

for task in tasks:

    print(f"\n- {task['task_name']}")
    print(f"  {task['description']}")



print("\n========== WORKER EXECUTION ==========")

results = []

with ThreadPoolExecutor(max_workers=min(len(tasks), 3)) as executor:

    future_tasks = {
        executor.submit(execute_task, task): task
        for task in tasks
    }

    for future in as_completed(future_tasks):

        task = future_tasks[future]

        try:

            result = future.result()

            results.append(result)

            print(f"\nCompleted: {task['task_name']}")

        except Exception as e:

            print(f"\nFailed: {task['task_name']} - {e}")



if results:

    print("\nCombining worker results...")

    try:

        final_result = combine_results(topic, results)

        print("\n========== FINAL RESULT ==========")

        console.print(Markdown(final_result))

    except Exception as e:

        print("\nFinal combination failed:", e)

        print("\n========== INDIVIDUAL WORKER RESULTS ==========")

        for result in results:

            print(f"\n========== {result['task_name']} ==========")

            console.print(Markdown(result["result"]))

else:

    print("\nNo workers completed their tasks successfully.")


print("\n========== COMPLETED ==========")
