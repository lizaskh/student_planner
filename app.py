from datetime import date, datetime
from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, get_db, close_db

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-before-deployment"
app.teardown_appcontext(close_db)

@app.before_request
def setup_database():
    init_db()

@app.route("/")
def dashboard():
    db = get_db()
    tasks = db.execute("""
        SELECT * FROM tasks
        ORDER BY CASE status WHEN 'Pending' THEN 0 WHEN 'In Progress' THEN 1 ELSE 2 END,
                 due_date IS NULL, due_date, id DESC
    """).fetchall()
    stats = {
        "total": db.execute("SELECT COUNT(*) FROM tasks").fetchone()[0],
        "pending": db.execute("SELECT COUNT(*) FROM tasks WHERE status='Pending'").fetchone()[0],
        "progress": db.execute("SELECT COUNT(*) FROM tasks WHERE status='In Progress'").fetchone()[0],
        "completed": db.execute("SELECT COUNT(*) FROM tasks WHERE status='Completed'").fetchone()[0],
    }
    return render_template("index.html", tasks=tasks, stats=stats, today=date.today().isoformat())

@app.route("/tasks/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()
    subject = request.form.get("subject", "").strip()
    due_date = request.form.get("due_date", "").strip()
    priority = request.form.get("priority", "Medium")
    description = request.form.get("description", "").strip()

    if not title:
        flash("Task title is required.", "error")
        return redirect(url_for("dashboard"))
    if len(title) > 100 or len(subject) > 60 or len(description) > 500:
        flash("Please shorten the text fields to the allowed length.", "error")
        return redirect(url_for("dashboard"))
    if priority not in ("Low", "Medium", "High"):
        flash("Invalid priority selected.", "error")
        return redirect(url_for("dashboard"))
    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            flash("Please enter a valid due date.", "error")
            return redirect(url_for("dashboard"))

    db = get_db()
    db.execute(
        "INSERT INTO tasks (title, subject, description, due_date, priority) VALUES (?, ?, ?, ?, ?)",
        (title, subject, description, due_date or None, priority)
    )
    db.commit()
    flash("Task added successfully.", "success")
    return redirect(url_for("dashboard"))

@app.route("/tasks/<int:task_id>/status", methods=["POST"])
def update_status(task_id):
    status = request.form.get("status")
    if status not in ("Pending", "In Progress", "Completed"):
        flash("Invalid status.", "error")
        return redirect(url_for("dashboard"))
    db = get_db()
    result = db.execute("UPDATE tasks SET status=? WHERE id=?", (status, task_id))
    db.commit()
    flash("Task status updated." if result.rowcount else "Task not found.", "success" if result.rowcount else "error")
    return redirect(url_for("dashboard"))

@app.route("/tasks/<int:task_id>/delete", methods=["POST"])
def delete_task(task_id):
    db = get_db()
    result = db.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    db.commit()
    flash("Task deleted." if result.rowcount else "Task not found.", "success" if result.rowcount else "error")
    return redirect(url_for("dashboard"))

@app.route("/tasks/<int:task_id>/edit", methods=["GET", "POST"])
def edit_task(task_id):
    db = get_db()
    task = db.execute("SELECT * FROM tasks WHERE id=?", (task_id,)).fetchone()
    if task is None:
        flash("Task not found.", "error")
        return redirect(url_for("dashboard"))
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        subject = request.form.get("subject", "").strip()
        description = request.form.get("description", "").strip()
        due_date = request.form.get("due_date", "").strip()
        priority = request.form.get("priority", "Medium")
        if not title or len(title) > 100 or len(subject) > 60 or len(description) > 500:
            flash("Title is required; check the maximum field lengths.", "error")
            return render_template("edit.html", task=task)
        if priority not in ("Low", "Medium", "High"):
            flash("Invalid priority.", "error")
            return render_template("edit.html", task=task)
        if due_date:
            try:
                datetime.strptime(due_date, "%Y-%m-%d")
            except ValueError:
                flash("Invalid date.", "error")
                return render_template("edit.html", task=task)
        db.execute("""UPDATE tasks SET title=?, subject=?, description=?, due_date=?, priority=?
                      WHERE id=?""",
                   (title, subject, description, due_date or None, priority, task_id))
        db.commit()
        flash("Task updated successfully.", "success")
        return redirect(url_for("dashboard"))
    return render_template("edit.html", task=task)

if __name__ == "__main__":
    app.run(debug=True)
