# 3-Tier Authentication App

A simple 3-tier web application demonstrating user authentication using Flask (Python) for the backend, MySQL for the database, and Nginx (or any static server) for the frontend. The project is fully containerized using Docker Compose.

---

## Architecture

- **Frontend:** Static files (HTML/CSS/JS), served by Nginx or Flask.
- **Backend:** Flask REST API for user signup, login, and logout.
- **Database:** MySQL 8, stores user credentials securely (hashed passwords).

---

## Features

- User registration and login with hashed passwords.
- Session-based authentication.
- RESTful API endpoints.
- Dockerized for easy deployment and local development.

---

## Folder Structure

```
3-tier/
│
├── Backend/
│   └── app.py
├── Frontend/
│   └── index.html (and other static files)
├── docker-compose.yml
└── db_data/ (created by Docker for MySQL persistence)
```

---

## Getting Started

### Prerequisites

- [Docker](https://www.docker.com/products/docker-desktop)
- [Docker Compose](https://docs.docker.com/compose/)

### Setup & Run

1. **Clone the repository:**
    ```sh
    git clone https://github.com/yourusername/3-tier.git
    cd 3-tier
    ```

2. **Build and start all services:**
    ```sh
    docker-compose up --build
    ```

3. **Access the app:**
    - Frontend: [http://localhost:8080](http://localhost:8080)
    - Backend API: [http://localhost:5000](http://localhost:5000)

---

## API Endpoints

| Method | Endpoint         | Description           |
|--------|-----------------|-----------------------|
| POST   | `/api/signup`   | Register new user     |
| POST   | `/api/login`    | Login user            |
| POST   | `/api/logout`   | Logout user           |

**Request/Response:**  
Send JSON or form data with `username` and `password`.

---

## Environment Variables

Set these in `docker-compose.yml` or as needed:

- `DB_HOST` (default: `db`)
- `DB_USER` (default: `root`)
- `DB_PASSWORD` (default: `rootpass`)
- `DB_NAME` (default: `authapp`)
- `FLASK_SECRET_KEY` (for session security)

---

## Database Persistence

- MySQL data is persisted in the `db_data` Docker volume or `./db_data` directory.

---

## Customization

- Update frontend files in the `Frontend/` directory.
- Extend backend logic in `Backend/app.py`.
