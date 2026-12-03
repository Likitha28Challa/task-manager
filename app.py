
from flask import Flask, render_template, request, jsonify
from storage import load_tasks, save_tasks
from uuid import uuid4

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


# READ TASKS
@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    return jsonify(load_tasks())


# CREATE TASK
@app.route("/api/tasks", methods=["POST"])
def create_task():
    data = request.get_json(silent=True) or {}
    title = data.get("title", "")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "Task title is required"}), 400

    tasks = load_tasks()

    task = {
        "id": str(uuid4()),
        "title": title.strip(),
        "completed": False
    }

    tasks.append(task)
    save_tasks(tasks)

    return jsonify(task), 201


# UPDATE TASK
@app.route("/api/tasks/<task_id>", methods=["PUT"])
def update_task(task_id):
    tasks = load_tasks()
    data = request.get_json(silent=True) or {}

    for task in tasks:
        if task["id"] == task_id:

            if "title" in data:
                title = data["title"]

                if not isinstance(title, str) or not title.strip():
                    return jsonify({"error": "Invalid title"}), 400

                task["title"] = title.strip()

            save_tasks(tasks)
            return jsonify(task)

    return jsonify({"error": "Task not found"}), 404


# DELETE TASK
@app.route("/api/tasks/<task_id>", methods=["DELETE"])
def delete_task(task_id):
    tasks = load_tasks()

    updated_tasks = [
        task for task in tasks
        if task["id"] != task_id
    ]

    if len(updated_tasks) == len(tasks):
        return jsonify({"error": "Task not found"}), 404

    save_tasks(updated_tasks)

    return jsonify({"message": "Task deleted"})


if __name__ == "__main__":
    app.run(port=5000)

