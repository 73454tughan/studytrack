// Current filter: "all", "pending", or "done"
let currentStatus = "all";

const taskForm = document.getElementById("task-form");
const taskList = document.getElementById("task-list");
const filterButtons = document.querySelectorAll(".filter-btn");

// Load tasks and stats when the page opens
document.addEventListener("DOMContentLoaded", () => {
    loadTasks();
    loadStats();
});

// Handle "Add Task" form submission
taskForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const newTask = {
        title: document.getElementById("title").value,
        description: document.getElementById("description").value,
        priority: document.getElementById("priority").value,
        due_date: document.getElementById("due_date").value,
    };

    const response = await fetch("/api/tasks", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(newTask),
    });

    if (response.ok) {
        taskForm.reset();
        loadTasks();
        loadStats();
    } else {
        const err = await response.json();
        alert(err.error || "Could not create task");
    }
});

// Handle filter buttons (All / Pending / Completed)
filterButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
        filterButtons.forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        currentStatus = btn.dataset.status;
        loadTasks();
    });
});

// Fetch tasks from the REST API and render them
async function loadTasks() {
    const response = await fetch(`/api/tasks?status=${currentStatus}`);
    const tasks = await response.json();

    taskList.innerHTML = "";

    if (tasks.length === 0) {
        taskList.innerHTML = `<div class="empty-message">No tasks found. Add one above!</div>`;
        return;
    }

    tasks.forEach((task) => {
        const item = document.createElement("div");
        item.className = `task-item ${task.completed ? "completed" : ""}`;

        item.innerHTML = `
            <div class="task-info">
                <div class="task-title">${escapeHtml(task.title)}</div>
                ${task.description ? `<div class="task-desc">${escapeHtml(task.description)}</div>` : ""}
                <div class="task-meta">
                    <span class="badge badge-${task.priority}">${task.priority}</span>
                    ${task.due_date ? `<span>Due: ${escapeHtml(task.due_date)}</span>` : ""}
                </div>
            </div>
            <div class="task-actions">
                <button class="btn-small btn-toggle" onclick="toggleTask(${task.id}, ${!task.completed})">
                    ${task.completed ? "Undo" : "Done"}
                </button>
                <button class="btn-small btn-delete" onclick="deleteTask(${task.id})">
                    Delete
                </button>
            </div>
        `;

        taskList.appendChild(item);
    });
}

// Fetch summary statistics from the REST API
async function loadStats() {
    const response = await fetch("/api/stats");
    const stats = await response.json();

    document.getElementById("stat-total").textContent = stats.total;
    document.getElementById("stat-pending").textContent = stats.pending;
    document.getElementById("stat-done").textContent = stats.done;
}

// Mark a task as completed or pending (PUT /api/tasks/<id>)
async function toggleTask(id, completed) {
    await fetch(`/api/tasks/${id}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ completed }),
    });
    loadTasks();
    loadStats();
}

// Delete a task (DELETE /api/tasks/<id>)
async function deleteTask(id) {
    await fetch(`/api/tasks/${id}`, { method: "DELETE" });
    loadTasks();
    loadStats();
}

// Prevent HTML injection when displaying user text
function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
}
