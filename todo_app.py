"""Simple CLI todo-list manager."""

import json
import os
import sys

DATA_FILE = "todos.json"


def load_todos():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE) as f:
        return json.load(f)


def save_todos(todos):
    with open(DATA_FILE, "w") as f:
        json.dump(todos, f, indent=2)


def add_todo(title):
    # TODO: validate that title is not empty or whitespace-only
    todos = load_todos()
    todo = {"id": len(todos) + 1, "title": title, "done": False}
    todos.append(todo)
    save_todos(todos)
    print(f"Added: {title}")


def remove_todo(todo_id):
    # TODO: print a helpful error message when the id is not found
    todos = load_todos()
    todos = [t for t in todos if t["id"] != todo_id]
    save_todos(todos)


def mark_complete(todo_id):
    todos = load_todos()
    for todo in todos:
        if todo["id"] == todo_id:
            todo["done"] = True
            save_todos(todos)
            print(f"Marked done: {todo['title']}")
            return
    print(f"No todo with id {todo_id}.")


def list_todos():
    todos = load_todos()
    if not todos:
        print("No todos yet.")
        return
    for todo in todos:
        status = "x" if todo["done"] else " "
        print(f"[{status}] {todo['id']}. {todo['title']}")


def main():
    commands = {"add": add_todo, "remove": remove_todo, "done": mark_complete, "list": list_todos}
    if len(sys.argv) < 2 or sys.argv[1] not in commands:
        print("Usage: todo_app.py <add|remove|done|list> [args]")
        sys.exit(1)

    cmd = sys.argv[1]
    if cmd == "add":
        if len(sys.argv) < 3:
            print("Usage: todo_app.py add <title>")
            sys.exit(1)
        add_todo(" ".join(sys.argv[2:]))
    elif cmd == "remove":
        remove_todo(int(sys.argv[2]))
    elif cmd == "done":
        mark_complete(int(sys.argv[2]))
    elif cmd == "list":
        list_todos()


if __name__ == "__main__":
    main()
