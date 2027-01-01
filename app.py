import os
from flask import Flask, jsonify, render_template, request
from database import get_connection, init_db, row_to_dict

app = Flask(__name__)

# Make sure the database table exists when the app starts
init_db()

ALLOWED_PRIORITIES = {"low", "medium", "high"}


# ---------------------------------------------------------
# FRONTEND ROUTE
# ---------------------------------------------------------
@app.route("/")
def index():
    """Serve the main web page."""
    return render_template("index.html")


# ---------------------------------------------------------
# REST API ROUTES
# ---------------------------------------------------------
@app.route("/api/health", methods=["GET"])
def health_check():
    """Simple endpoint to check that the server is running."""
    return jsonify({"status": "ok"}), 200


@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    """Return all tasks. Optional query param: ?status=pending or ?status=done"""
    status = request.args.get("status", "all")

    conn = get_connection()
    if status == "pending":
        rows = conn.execute(
            "SELECT * FROM tasks WHERE completed = 0 ORDER BY id DESC"
        ).fetchall()
    elif status == "done":
        rows = conn.execute(
            "SELECT * FROM tasks WHERE completed = 1 ORDER BY id DESC"
        ).fetchall()
    else:
        rows = conn.execute("SELECT * FROM tasks ORDER BY id DESC").fetchall()
    conn.close()

    tasks = [row_to_dict(row) for row in rows]
    return jsonify(tasks), 200


@app.route("/api/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    """Return a single task by its ID."""
    conn = get_connection()
    row = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    conn.close()

    if row is None:
        return jsonify({"error": "Task not found"}), 404

    return jsonify(row_to_dict(row)), 200


@app.route("/api/tasks", methods=["POST"])
def create_task():
    """Create a new task from JSON data."""
    data = request.get_json(silent=True) or {}
    title = str(data.get("title", "")).strip()

    if not title:
        return jsonify({"error": "Title is required"}), 400

    description = str(data.get("description", "")).strip()
    priority = str(data.get("priority", "medium")).lower()
    if priority not in ALLOWED_PRIORITIES:
        priority = "medium"
    due_date = str(data.get("due_date", "")).strip()

    conn = get_connection()
    cursor = conn.execute(
        """
        INSERT INTO tasks (title, description, priority, due_date)
        VALUES (?, ?, ?, ?)
        """,
        (title, description, priority, due_date),
    )
    new_id = cursor.lastrowid
    conn.commit()

    row = conn.execute("SELECT * FROM tasks WHERE id = ?", (new_id,)).fetchone()
    conn.close()

    return jsonify(row_to_dict(row)), 201


@app.route("/api/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    """Update an existing task (title, description, priority, due_date, or completed)."""
    conn = get_connection()
    row = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()

    if row is None:
        conn.close()
        return jsonify({"error": "Task not found"}), 404

    data = request.get_json(silent=True) or {}

    title = str(data.get("title", row["title"])).strip()
    if not title:
        conn.close()
        return jsonify({"error": "Title cannot be empty"}), 400

    description = str(data.get("description", row["description"])).strip()
    priority = str(data.get("priority", row["priority"])).lower()
    if priority not in ALLOWED_PRIORITIES:
        priority = row["priority"]

    due_date = str(data.get("due_date", row["due_date"])).strip()
    completed = int(bool(data.get("completed", row["completed"])))

    conn.execute(
        """
        UPDATE tasks
        SET title = ?, description = ?, priority = ?, due_date = ?, completed = ?
        WHERE id = ?
        """,
        (title, description, priority, due_date, completed, task_id),
    )
    conn.commit()

    updated_row = conn.execute(
        "SELECT * FROM tasks WHERE id = ?", (task_id,)
    ).fetchone()
    conn.close()

    return jsonify(row_to_dict(updated_row)), 200


@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    """Delete a task by its ID."""
    conn = get_connection()
    cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Task not found"}), 404

    return jsonify({"message": "Task deleted"}), 200


@app.route("/api/stats", methods=["GET"])
def get_stats():
    """Return simple counts of total, completed, and pending tasks."""
    conn = get_connection()
    total = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
    done = conn.execute(
        "SELECT COUNT(*) FROM tasks WHERE completed = 1"
    ).fetchone()[0]
    conn.close()

    return jsonify({"total": total, "done": done, "pending": total - done}), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
