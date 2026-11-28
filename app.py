from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)

# Beginner-friendly storage: tasks live in memory while the app is running.
tasks = []
next_task_id = 1

PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>My To-Do List</title>
  <style>
    body { max-width: 680px; margin: 48px auto; padding: 0 18px; font: 16px/1.5 Arial, sans-serif; color: #202938; background: #f4f7fb; }
    main { background: white; padding: 28px; border-radius: 14px; box-shadow: 0 4px 18px #17255418; }
    h1 { margin-top: 0; }
    form.add { display: flex; gap: 8px; }
    input[type=text] { flex: 1; min-width: 0; padding: 10px; border: 1px solid #cbd5e1; border-radius: 6px; }
    button { padding: 9px 13px; border: 0; border-radius: 6px; background: #2563eb; color: white; cursor: pointer; }
    ul { list-style: none; padding: 0; }
    li { display: flex; align-items: center; gap: 10px; padding: 10px 0; border-bottom: 1px solid #e2e8f0; }
    li span { flex: 1; }
    li.done span { color: #64748b; text-decoration: line-through; }
    .inline { display: inline; }
    .delete { background: #dc2626; }
    .empty { color: #64748b; }
  </style>
</head>
<body><main>
  <h1>My To-Do List</h1>
  <p>Add a task, mark it done, or remove it.</p>
  <form class="add" action="{{ url_for('add_task') }}" method="post">
    <input type="text" name="task" placeholder="What do you need to do?" maxlength="120" required>
    <button type="submit">Add task</button>
  </form>
  {% if tasks %}<ul>
    {% for task in tasks %}
    <li class="{{ 'done' if task.done else '' }}">
      <form class="inline" action="{{ url_for('toggle_task', task_id=task.id) }}" method="post">
        <button type="submit">{{ 'Undo' if task.done else 'Done' }}</button>
      </form>
      <span>{{ task.text }}</span>
      <form class="inline" action="{{ url_for('delete_task', task_id=task.id) }}" method="post">
        <button class="delete" type="submit">Delete</button>
      </form>
    </li>
    {% endfor %}
  </ul>{% else %}<p class="empty">No tasks yet. Add your first one above.</p>{% endif %}
</main></body></html>"""


@app.get("/")
def index():
    return render_template_string(PAGE, tasks=tasks)


@app.post("/add")
def add_task():
    global next_task_id
    text = request.form.get("task", "").strip()
    if text:
        tasks.append({"id": next_task_id, "text": text, "done": False})
        next_task_id += 1
    return redirect(url_for("index"))


@app.post("/toggle/<int:task_id>")
def toggle_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            break
    return redirect(url_for("index"))


@app.post("/delete/<int:task_id>")
def delete_task(task_id):
    tasks[:] = [task for task in tasks if task["id"] != task_id]
    return redirect(url_for("index"))


if __name__ == "__main__":
    # Listen on all interfaces so the container's published port can reach Flask.
    app.run(host="0.0.0.0", port=5000)
