<div align="center">

<img src="https://capsule-render.vercel.app/api?type=soft&color=0:090a0f,55:111827,100:1e293b&height=175&section=header&text=Quiz%20Master&fontSize=38&fontColor=f8fafc&fontAlignY=42&desc=Hierarchical%20Timed%20Assessment%20and%20Score%20Tracking%20Platform&descColor=94a3b8&descAlignY=66&descSize=15&animation=fadeIn" width="100%" alt="Quiz Master Banner" />

<p>
  <a href="https://github.com/j-pushkaraj/Quizz-Master/stargazers"><img src="https://img.shields.io/github/stars/j-pushkaraj/Quizz-Master?logo=github&style=flat-square&labelColor=090A0F&logoColor=E2E8F0&color=1E293B" alt="GitHub Stars" /></a>
  <a href="https://github.com/j-pushkaraj/Quizz-Master/network/members"><img src="https://img.shields.io/github/forks/j-pushkaraj/Quizz-Master?logo=github&style=flat-square&labelColor=090A0F&logoColor=E2E8F0&color=1E293B" alt="GitHub Forks" /></a>
  <img src="https://img.shields.io/github/repo-size/j-pushkaraj/Quizz-Master?style=flat-square&labelColor=090A0F&color=1E293B" alt="Repo Size" />
  <img src="https://img.shields.io/github/last-commit/j-pushkaraj/Quizz-Master?style=flat-square&labelColor=090A0F&color=1E293B" alt="Last Commit" />
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.x-1E293B?logo=python&style=flat-square&labelColor=090A0F&logoColor=E2E8F0" alt="Python" />
  <img src="https://img.shields.io/badge/Flask-1E293B?logo=flask&style=flat-square&labelColor=090A0F&logoColor=E2E8F0" alt="Flask" />
  <img src="https://img.shields.io/badge/SQLAlchemy-1E293B?logo=sqlalchemy&style=flat-square&labelColor=090A0F&logoColor=E2E8F0" alt="SQLAlchemy" />
  <img src="https://img.shields.io/badge/Bootstrap-5.3-1E293B?logo=bootstrap&style=flat-square&labelColor=090A0F&logoColor=E2E8F0" alt="Bootstrap" />
  <img src="https://img.shields.io/badge/Jinja2-1E293B?logo=jinja&style=flat-square&labelColor=090A0F&logoColor=E2E8F0" alt="Jinja2" />
  <img src="https://img.shields.io/badge/SQLite-1E293B?logo=sqlite&style=flat-square&labelColor=090A0F&logoColor=E2E8F0" alt="SQLite" />
</p>

<p>
  <a href="#overview"><strong>Overview</strong></a> •
  <a href="#features"><strong>Features</strong></a> •
  <a href="#architecture"><strong>Architecture</strong></a> •
  <a href="#tech-stack"><strong>Tech Stack</strong></a> •
  <a href="#getting-started"><strong>Getting Started</strong></a> •
  <a href="#routes"><strong>Routes & Models</strong></a> •
  <a href="#structure"><strong>Structure</strong></a>
</p>

</div>

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg" width="100%" alt="" />
</div>

<a id="overview"></a>
## Overview

**Quiz Master** is a modular, MVC-structured web assessment platform built with **Flask**, **SQLAlchemy**, **SQLite**, and **Bootstrap 5.3**. It organizes educational assessments into a clean three-tier academic hierarchy — **Subjects → Chapters → Timed Quizzes** — empowering educators to curate multiple-choice exams while students take timed quizzes and track historical scores.

Key engineering highlights:

- **📚 Hierarchical Curriculum Organization**: Clean relational modeling linking `Subject → Chapter → Quiz → Question` with cascading deletes for referential integrity.
- **⏱️ Server-Validated Timed Assessments**: Records an ISO `start_time` when a quiz begins and validates elapsed duration against `quiz.duration` (in minutes) upon submission to enforce exam time limits server-side.
- **⚡ Instant Auto-Grading & Score Ledger**: Automatically evaluates 4-option multiple-choice responses (`option1`–`option4`), computes exact scores (`score / total_questions`), and records timestamped attempts in `Score`.
- **🧩 Clean MVC Blueprint Architecture**: Separation of concerns across `models/` (`user`, `subject`, `quiz`), `controllers/` (`auth`, `admin`, `user`, `quiz`), and role-organized Jinja2 `templates/`.

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg" width="100%" alt="" />
</div>

<a id="features"></a>
## Role-Based Features Showcase

| Role | Core Capabilities | Platform Highlights |
|---|---|---|
| **🛡️ Administrator** | • Executive dashboard displaying total registered users, total quizzes, and total subjects<br>• Full Subject & Chapter management (create and delete subjects and nested chapters)<br>• Quiz creation tied to specific chapters with configurable time limits (minutes) | • Registered student directory (`/admin/users`)<br>• Dedicated admin login routing via `/login`<br>• Cascading cleanup when quizzes or parent records are removed |
| **🎓 Student / Learner** | • Self-registration (`/signup`) capturing name, email, password, and class/grade<br>• Personalized dashboard (`/user/dashboard`) listing available quizzes alongside score cards<br>• Timed 4-option MCQ exam interface (`/quiz/take/<quiz_id>`) | • Server-side time-limit enforcement against `quiz.duration`<br>• Instant grading with persistent attempt history (`/user/my-quizzes`)<br>• Profile editing for name and class (`/user/profile`) |

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg" width="100%" alt="" />
</div>

<a id="architecture"></a>
## System Architecture

```mermaid
flowchart TD
    subgraph Client["Frontend UI - Bootstrap 5.3 + Poppins + Jinja2"]
        PublicUI["Landing & Auth Pages (/, /login, /signup)"]
        AdminUI["Admin Console (/admin/*)"]
        UserUI["Student Dashboard & History (/user/*)"]
        ExamUI["Timed Quiz Runner (/quiz/take/:id)"]
    end

    subgraph Controllers["Flask MVC Blueprints (app.py - Port 5000)"]
        AuthBP["auth Blueprint (Session Auth)"]
        AdminBP["admin Blueprint (/admin)"]
        UserBP["user Blueprint (/user)"]
        QuizBP["quizz Blueprint (/quiz)"]
    end

    subgraph Models["SQLAlchemy ORM (models/)"]
        UserM["User & Score Models"]
        CurrM["Subject & Chapter Models"]
        QuizM["Quiz & Question Models"]
    end

    DB[("SQLite - instance/quiz_master.db")]

    PublicUI --> AuthBP
    AdminUI --> AdminBP
    UserUI --> UserBP
    ExamUI --> QuizBP

    AuthBP --> UserM
    AdminBP --> CurrM
    AdminBP --> QuizM
    AdminBP --> UserM
    UserBP --> UserM
    UserBP --> QuizM
    QuizBP --> QuizM
    QuizBP --> UserM

    UserM --> DB
    CurrM --> DB
    QuizM --> DB

    style PublicUI fill:#0f172a,stroke:#64748b,stroke-width:1.5px,color:#f8fafc
    style AdminUI fill:#111827,stroke:#818cf8,stroke-width:1.5px,color:#f8fafc
    style UserUI fill:#1e293b,stroke:#94a3b8,stroke-width:1.5px,color:#f8fafc
    style ExamUI fill:#0b1120,stroke:#38bdf8,stroke-width:1.5px,color:#f8fafc
    style AuthBP fill:#171c2b,stroke:#a5b4fc,stroke-width:1.5px,color:#f8fafc
    style AdminBP fill:#0f172a,stroke:#64748b,stroke-width:1.5px,color:#f8fafc
    style UserBP fill:#111827,stroke:#818cf8,stroke-width:1.5px,color:#f8fafc
    style QuizBP fill:#1e293b,stroke:#94a3b8,stroke-width:1.5px,color:#f8fafc
    style UserM fill:#0b1120,stroke:#38bdf8,stroke-width:1.5px,color:#f8fafc
    style CurrM fill:#171c2b,stroke:#a5b4fc,stroke-width:1.5px,color:#f8fafc
    style QuizM fill:#0f172a,stroke:#64748b,stroke-width:1.5px,color:#f8fafc
    style DB fill:#111827,stroke:#818cf8,stroke-width:1.5px,color:#f8fafc
```

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg" width="100%" alt="" />
</div>

<a id="tech-stack"></a>
## Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Web Framework** | ![Flask](https://img.shields.io/badge/Flask-1E293B?logo=flask&style=flat-square&labelColor=090A0F&logoColor=E2E8F0) | Modular Blueprint controllers (`auth`, `admin`, `user`, `quizz`) and session handling |
| **ORM & Database** | ![SQLAlchemy](https://img.shields.io/badge/Flask--SQLAlchemy-1E293B?logo=sqlalchemy&style=flat-square&labelColor=090A0F&logoColor=E2E8F0) ![SQLite](https://img.shields.io/badge/SQLite-1E293B?logo=sqlite&style=flat-square&labelColor=090A0F&logoColor=E2E8F0) | Hierarchical relational schema (`User`, `Subject`, `Chapter`, `Quiz`, `Question`, `Score`) |
| **Templating** | ![Jinja2](https://img.shields.io/badge/Jinja2-1E293B?logo=jinja&style=flat-square&labelColor=090A0F&logoColor=E2E8F0) | Shared `base.html` layout with role-segmented views |
| **UI & Typography** | ![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3.1-1E293B?logo=bootstrap&style=flat-square&labelColor=090A0F&logoColor=E2E8F0) ![CSS3](https://img.shields.io/badge/Custom_CSS_%2B_Poppins-1E293B?logo=css3&style=flat-square&labelColor=090A0F&logoColor=E2E8F0) | Responsive cards, quiz radio controls, and playful floating educational icon backdrop |

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg" width="100%" alt="" />
</div>

<a id="getting-started"></a>
## Getting Started

### Prerequisites
- **Python** `3.8+`

### Installation & Running Locally

1. **Clone the repository**:
   ```bash
   git clone https://github.com/j-pushkaraj/Quizz-Master.git
   cd Quizz-Master
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate       # Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install flask flask-sqlalchemy
   ```

4. **Start the application**:
   ```bash
   python app.py
   ```
   > Automatically initializes all SQLite tables inside `instance/quiz_master.db` on startup. Open **`http://127.0.0.1:5000`**.

### Default Admin Credentials

| Role | Email | Password |
|---|---|---|
| **Administrator** | `admin@gmail.com` | `admin@12345` |

> Students can self-register with their name, email, class, and password at `/signup`.

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg" width="100%" alt="" />
</div>

<a id="routes"></a>
## Application Routes & Data Models

<details open>
<summary><strong>Click to expand / collapse Blueprints & Schema Summary</strong></summary>

### Blueprint Routes
| Blueprint | Method | Route | Description |
|---|---|---|---|
| **Core / Auth** | `GET` | `/` | Public home page |
| **Core / Auth** | `GET` / `POST` | `/login` | Unified login routing Admin (`admin@gmail.com`) and Students to respective dashboards |
| **Core / Auth** | `GET` / `POST` | `/signup` | Student account registration (`name`, `email`, `password`, `class`) |
| **Core / Auth** | `GET` | `/logout` | Clears active session and redirects to login |
| **Admin** (`/admin`) | `GET` | `/admin/dashboard` | KPI overview (`total_users`, `total_quizzes`, `total_subjects`) |
| **Admin** (`/admin`) | `GET` / `POST` | `/admin/subjects` | List or create academic subjects |
| **Admin** (`/admin`) | `GET` | `/admin/subject/<subject_id>/delete` | Delete a subject record |
| **Admin** (`/admin`) | `GET` / `POST` | `/admin/subject/<subject_id>/chapters` | List or create chapters nested under a subject |
| **Admin** (`/admin`) | `GET` | `/admin/chapter/<chapter_id>/delete` | Delete a chapter record |
| **Admin** (`/admin`) | `GET` / `POST` | `/admin/quizzes` | List or create chapter-linked timed quizzes |
| **Admin** (`/admin`) | `GET` | `/admin/users` | View all registered student accounts |
| **User** (`/user`) | `GET` | `/user/dashboard` | Available quiz catalog + user score summary |
| **User** (`/user`) | `GET` / `POST` | `/user/profile` | View and update student name and class |
| **User** (`/user`) | `GET` | `/user/my-quizzes` | Completed quiz history and scores |
| **User** (`/user`) | `GET` / `POST` | `/user/take-quiz/<quiz_id>` | Take and submit a quiz from the user blueprint |
| **Quiz** (`/quiz`) | `GET` / `POST` | `/quiz/take/<quiz_id>` | Timed quiz runner with server-side duration validation & auto-grading |

### Relational Models (`models/`)
- **`User`**: `id`, `name`, `email`, `password`, `classes`, `created_at` → 1:N `Score`
- **`Subject`**: `id`, `name`, `description` → 1:N `Chapter`
- **`Chapter`**: `id`, `name`, `subject_id`, `description` → 1:N `Quiz`
- **`Quiz`**: `id`, `title`, `chapter_id`, `duration` *(minutes)*, `created_at` → 1:N `Question`, 1:N `Score`
- **`Question`**: `id`, `quiz_id`, `question_text`, `option1`..`option4`, `correct_answer` *(1–4)*, `created_at`
- **`Score`**: `id`, `user_id`, `quiz_id`, `score`, `total_questions`, `attempt_date`

</details>

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg" width="100%" alt="" />
</div>

<a id="structure"></a>
## Project Structure

```text
Quizz-Master/
├── app.py                         # Flask entrypoint, SQLAlchemy init & blueprint registration (Port 5000)
├── controllers/
│   ├── auth.py                    # Login, signup & logout routes
│   ├── admin.py                   # Admin dashboard, subjects, chapters, quizzes & users management
│   ├── user.py                    # Student dashboard, profile & completed quiz history
│   └── quiz.py                    # Timed quiz delivery, duration check & MCQ grading
├── models/
│   ├── __init__.py                # Shared SQLAlchemy db instance
│   ├── user.py                    # User model & score helper
│   ├── subject.py                 # Subject & Chapter hierarchy models
│   └── quiz.py                    # Quiz, Question & Score models
├── instance/
│   └── quiz_master.db             # SQLite database file
├── static/
│   ├── css/style.css              # Custom styling & background animations
│   └── images/bg.png              # Visual background asset
├── templates/
│   ├── base.html                  # Bootstrap 5.3 + Poppins shared template
│   ├── index.html                 # Public landing page
│   ├── auth/                      # login.html, signup.html
│   ├── admin/                     # dashboard.html, subjects.html, chapters.html, quiz.html, users.html
│   ├── user/                      # dashboard.html, my_quizzes.html, profile.html, quiz.html
│   └── quiz/                      # create.html, add_questions.html, take.html, view.html
└── README.md
```

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg" width="100%" alt="" />
</div>

## Author

<div align="center">

Built by **[Pushkaraj Joshi](https://github.com/j-pushkaraj)** · Repository: [Quizz-Master](https://github.com/j-pushkaraj/Quizz-Master)

<img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/footer.svg" width="100%" alt="Footer Wave" />

</div>
