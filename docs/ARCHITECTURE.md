# Architecture Documentation

## 1. System Overview

StudyTrack uses a clean, easy-to-maintain 3-tier web architecture:

1. **Presentation Layer (Frontend)** — `templates/index.html`, `static/style.css`, `static/app.js`
   - Runs in the user's web browser.
   - Uses standard HTML5, CSS3, and Vanilla JavaScript (`fetch()` API).
   - Sends JSON requests to the Flask backend and dynamically renders tasks without reloading the page.

2. **Application Layer (REST API)** — `app.py`
   - Built with **Python** and **Flask**.
   - Serves the initial HTML page on `/` and exposes JSON REST endpoints under `/api/*`.
   - Validates incoming data (e.g., rejects empty task titles with HTTP `400 Bad Request`).

3. **Data Layer (Persistent Storage)** — `database.py` + `tasks.db`
   - Uses **SQLite**, a lightweight file-based relational database built into Python.
   - Automatically initializes the `tasks` table on startup via `init_db()`.
   - Uses parameterized SQL queries (`?` placeholders) to prevent SQL injection.

---

## 2. Database Schema

Table: **`tasks`**

| Column | Type | Constraints / Default | Description |
| :--- | :--- | :--- | :--- |
| `id` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Unique task ID |
| `title` | `TEXT` | `NOT NULL` | Short task title |
| `description` | `TEXT` | `DEFAULT ''` | Optional task notes |
| `priority` | `TEXT` | `DEFAULT 'medium'` | `low`, `medium`, or `high` |
| `due_date` | `TEXT` | `DEFAULT ''` | Optional deadline (`YYYY-MM-DD`) |
| `completed` | `INTEGER` | `DEFAULT 0` | `0` = pending, `1` = completed |
| `created_at` | `TEXT` | `DEFAULT CURRENT_TIMESTAMP` | Creation timestamp |

---

## 3. Request Flow Example (Creating a Task)

```mermaid
sequenceDiagram
    participant U as User (Browser)
    participant JS as static/app.js
    participant API as Flask (app.py)
    participant DB as SQLite (tasks.db)

    U->>JS: Fills form & clicks "Add Task"
    JS->>API: POST /api/tasks (JSON body)
    API->>API: Validate title & priority
    API->>DB: INSERT INTO tasks (...) VALUES (?, ?, ?, ?)
    DB-->>API: Returns new row ID
    API-->>JS: HTTP 201 Created + task JSON
    JS->>U: Updates task list & statistics
```

---

## 4. Project Directory Structure

```text
UMID/
├── app.py                  # Flask server & REST API routes
├── database.py             # SQLite connection & table initialization
├── requirements.txt        # Python dependencies (Flask, gunicorn)
├── Procfile                # Production start command for cloud deployment
├── templates/
│   └── index.html          # Main web page
├── static/
│   ├── style.css           # Styling
│   └── app.js              # Frontend fetch() calls & DOM updates
├── tests/
│   └── test_api.py         # Automated pytest tests for REST API
└── docs/
    ├── ARCHITECTURE.md     # This document
    └── screenshots/        # Application screenshots
```
