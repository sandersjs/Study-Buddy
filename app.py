import json
import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

DATA_FILE = os.path.join("data", "tasks.json")

# Ensure data directory and file exist
os.makedirs("data", exist_ok=True)
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump([], f)

def load_tasks():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

@app.route("/")
def index():
    tasks = load_tasks()
    return render_template("index.html", tasks=tasks)

@app.route("/tasks", methods=["GET", "POST"])
def tasks():
    tasks = load_tasks()
    message = None

    if request.method == "POST":
        task = request.form.get("task")
        tasks.append({"text": task, "done": False})
        save_tasks(tasks)
        message = f"Task '{task}' added successfully!"

    return render_template("page1.html", tasks=tasks, message=message)

@app.route("/delete/<int:index>", methods=["POST"])
def delete_task(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        deleted = tasks.pop(index)
        save_tasks(tasks)
        message = f"Deleted task '{deleted['text']}'"
    else:
        message = "Task not found."
    return render_template("page1.html", tasks=tasks, message=message)

@app.route("/complete/<int:index>", methods=["POST"])
def complete_task(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        save_tasks(tasks)
        message = f"Marked task '{tasks[index]['text']}' as completed!"
    else:
        message = "Task not found."
    return render_template("page1.html", tasks=tasks, message=message)

@app.route("/reset", methods=["POST"])
def reset_tasks():
    save_tasks([])
    message = "All tasks have been cleared."
    return render_template("page1.html", tasks=[], message=message)

@app.route("/quotes")
def quotes():
    quotes_list = [
        "Success is the sum of small efforts, repeated day in and day out.",
        "Don’t watch the clock; do what it does. Keep going.",
        "The secret of getting ahead is getting started."
    ]
    return render_template("page2.html", quotes=quotes_list)

if __name__ == "__main__":
    app.run(debug=True)