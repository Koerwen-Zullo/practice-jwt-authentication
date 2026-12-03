<div align="center">

<!-- Animated Neon Header Banner -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:090d16,50:6a00f4,100:00f5d4&height=200&section=header&text=PRACTICE%20JWT%20AUTH&fontSize=48&fontColor=00f5d4&fontAlignY=38&desc=Flask%20and%20React%20JWT%20Auth&descAlignY=58&descColor=ff007f" width="100%" />

<!-- Neon Typing Tagline -->
<a href="https://github.com/Koerwen-Zullo/practice-jwt-authentication">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1000&color=00F5D4&center=true&vCenter=true&width=680&lines=Flask+JWT+Extended+%26+SQLAlchemy+Backend;React+19+CRA+Client+Scaffold;CORS+Credentials+%26+Token+Lifetimes;Work-in-Progress+Authentication+Practice" alt="Typing SVG" />
</a>

<br/>

<!-- Neon Shields.io Badges -->
![Python](https://img.shields.io/badge/BACKEND-FLASK%20%2B%20JWT-090d16?style=for-the-badge&logo=python&logoColor=00f5d4&labelColor=141b2d&color=00f5d4)
![React](https://img.shields.io/badge/FRONTEND-REACT%2019-090d16?style=for-the-badge&logo=react&logoColor=ff007f&labelColor=141b2d&color=ff007f)
![SQLite](https://img.shields.io/badge/DB-SQLITE%20%2F%20SQLALCHEMY-090d16?style=for-the-badge&logo=sqlite&logoColor=9b5de5&labelColor=141b2d&color=9b5de5)
![Status](https://img.shields.io/badge/STATUS-WIP%20SANDBOX-090d16?style=for-the-badge&logo=git&logoColor=00bbf9&labelColor=141b2d&color=00bbf9)

</div>

---

## `⚡` Overview

**practice-jwt-authentication** is a work-in-progress full-stack practice sandbox pairing a **Flask** backend (`Flask-JWT-Extended`, `Flask-SQLAlchemy`, `Flask-Bcrypt`, `Flask-CORS`) with a **React 19** (`react-scripts` / Create React App) frontend to explore token-based authentication flows[cite: 5].

> [!NOTE]
> **Current Checkpoint Status:** This repository captures an early work-in-progress checkpoint—the Flask app factory, JWT configuration, `User` model, and initial `/api/Register` validation are set up alongside a starter React 19 client, while full registration persistence, login/refresh routes, and frontend auth UI are still in progress[cite: 5].

---

## `✦` Current Architecture & Modules

| Layer | File / Module | Current State |
| :--- | :--- | :--- |
| **`⚙️` App Factory** | `backend/main/__init__.py` | Initializes SQLite (`local.db`), `SQLAlchemy`, `Bcrypt`, `JWTManager` (`1h` access / `7d` refresh), `/api` blueprint, and CORS for `http://localhost:3000`. |
| **`🗄️` Data Model** | `backend/main/schema/models.py` | Defines the `User` model with `id`, unique `username`, `password`, and unique `email` columns. |
| **`🔐` Auth Blueprint** | `backend/main/authentication/auth.py` | Starts the `/api/Register` `POST` endpoint with JSON payload extraction and required-field validation. |
| **`💻` React Client** | `frontend/src/App.js` | Contains the default React 19 Create React App template ready for auth state and API integration. |[cite: 5]

---

## `🧬` System Flow

```mermaid
flowchart LR
    Client([React 19 Frontend<br/>localhost:3000]) -->|CORS + Credentials<br/>/api/*| API[Flask Auth Blueprint<br/>/api/Register]
    API --> JWT[Flask-JWT-Extended<br/>1h Access / 7d Refresh]
    API --> ORM[Flask-SQLAlchemy<br/>User Model]
    ORM --> DB[(SQLite<br/>local.db)]
```[cite: 5]

---

## `📂` Directory Structure

```text
practice-jwt-authentication/
├── backend/
│   ├── app.py                              # Entry point creating app, tables, & debug server
│   └── main/
│       ├── __init__.py                       # Flask app factory, JWT/DB/Bcrypt init, & CORS config
│       ├── authentication/
│       │   └── auth.py                       # /api/Register blueprint & validation draft
│       ├── routes/
│       │   └── views.py                      # Placeholder route module
│       └── schema/
│           ├── __init__.py                   # Schema package init
│           └── models.py                     # SQLAlchemy User table definition
└── frontend/
    ├── package.json                          # React 19 & react-scripts 5.0.1 dependencies
