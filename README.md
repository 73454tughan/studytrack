# StudyTrack — Simple Student Task Manager

**Course:** Semester Project – Team Project IT  
**Live Application URL:** `https://studytrack-9t5p.onrender.com` *(replace after deploying to Render)*  
**GitHub Repository:** `https://github.com/73454tughan/studytrack`

---

## 1. Overview

**StudyTrack** is a lightweight web application that helps students manage their assignments, deadlines, and priorities.  
It is built with a **Python (Flask) REST API**, a persistent **SQLite** database, and a clean **HTML/CSS/JavaScript** frontend with zero heavy frameworks.

### Key Features
- Create tasks with a title, description, priority (`low`, `medium`, `high`), and due date.
- Mark tasks as **Completed** or **Pending** (undo).
- Filter tasks by status (**All**, **Pending**, **Completed**).
- Delete tasks permanently.
- Live task counters (**Total**, **Pending**, **Completed**).
- Persistent storage using SQLite (`tasks.db`).

---

## 2. Screenshots

### Main Dashboard
![StudyTrack Main View](docs/screenshots/app_home.png)

### Filtered View (Pending Tasks)
![StudyTrack Pending View](docs/screenshots/app_filtered.png)

---

## 3. Architecture

The application follows a simple **Client–Server (3-Layer)** architecture:

```mermaid
flowchart LR
    A[Browser UI<br/>HTML / CSS / JS] -->|HTTP JSON<br/>GET, POST, PUT, DELETE| B[Flask Backend<br/>app.py]
    B -->|SQL Queries| C[(SQLite Database<br/>tasks.db)]
```

For full details, see [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

### REST API Endpoints

| Method | Endpoint | Description | Status Codes |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/health` | Check if the backend is running | `200` |
| `GET` | `/api/tasks` | List all tasks (optional `?status=pending` or `?status=done`) | `200` |
| `GET` | `/api/tasks/<id>` | Get a single task by ID | `200`, `404` |
| `POST` | `/api/tasks` | Create a new task (JSON body) | `201`, `400` |
| `PUT` | `/api/tasks/<id>` | Update an existing task | `200`, `400`, `404` |
| `DELETE` | `/api/tasks/<id>` | Delete a task by ID | `200`, `404` |
| `GET` | `/api/stats` | Get total, pending, and completed task counts | `200` |

---

## 4. Local Setup & Running Instructions

### Prerequisites
- Python 3.9 or newer
- Git

### Step-by-Step Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/73454tughan/studytrack.git
   cd studytrack
   ```

2. **Create and activate a virtual environment**
   - On Windows (PowerShell):
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - On macOS / Linux:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open in your browser**  
   Visit [http://127.0.0.1:5000](http://127.0.0.1:5000).

### Running Automated Tests
```bash
pip install pytest
pytest -v
```

---

## 5. Free Public Deployment (For Grades Above 3.5)

This project is pre-configured with `requirements.txt` and `Procfile` for free hosting on **Render.com**:

1. Push this repository to GitHub.
2. Go to [https://render.com](https://render.com) and sign in with GitHub.
3. Click **New +** -> **Web Service** and select your repository.
4. Use these settings:
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Instance Type:** Free
5. Click **Create Web Service**. Render will give you a public URL like `https://studytrack-xxxx.onrender.com`.
6. Paste that URL at the top of this `README.md` and submit both links on Platon.

---

## 6. Team Members & Contributions

| Team Member | Role | Main Contributions |
| :--- | :--- | :--- |
| **Tughanbulut Kurtulush** | Backend & Database | SQLite schema (`database.py`), Flask REST API endpoints (`app.py`), automated API tests (`tests/test_api.py`), deployment setup |
| **Umud Kalbizada** | Frontend & Documentation | User interface (`templates/index.html`, `static/style.css`), API integration (`static/app.js`), architecture documentation, screenshots & `README.md` |

---

## 7. Additional Documentation
- [Architecture Documentation](docs/ARCHITECTURE.md)
