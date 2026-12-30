import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).with_name("tasks.json")


def print_usage():
    print("Commands:")
    print("  list            show every task")
    print("  add <title>     add a new task")
    print("  done <number>   mark a task as finished")


def load_tasks():
    """Return the list of task dictionaries stored in DATA_FILE."""
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, encoding="utf-8") as file:
        return json.load(file)


def save_tasks(tasks):
    """Write the task list to DATA_FILE."""
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


def main(args):
    tasks = load_tasks()
    if not args:
        print_usage()
        return
    command = args[0].lower()
    if command == "list":
        if not tasks:
            print("No tasks yet.")
            return
        for i, task in enumerate(tasks, start=1):
            mark = "x" if task.get("done") else " "
            print(f"{i}. [{mark}] {task.get('title', '')}")
    elif command == "add":
        title = " ".join(args[1:]).strip()
        if not title:
            print("Please provide a non-empty task title.")
            return
        tasks.append({"title": title, "done": False})
        save_tasks(tasks)
        print(f"Added: {title}")
    elif command == "done":
        if len(args) < 2:
            print("Please provide a task number.")
            return
        try:
            index = int(args[1])
        except ValueError:
            print("Task number must be a valid integer.")
            return
        if index < 1 or index > len(tasks):
            print(f"Please choose a task number between 1 and {len(tasks)}.")
            return
        tasks[index - 1]["done"] = True
        save_tasks(tasks)
        print(f"Marked task {index} as done: {tasks[index - 1]['title']}")
    else:
        print(f"Unknown command: {command}")
        print_usage()


if __name__ == "__main__":
    main(sys.argv[1:])