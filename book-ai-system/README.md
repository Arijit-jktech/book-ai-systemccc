 Book AI System

A modern, asynchronous FastAPI application for managing books, reviews, and AI-generated summaries. This project demonstrates production-grade architecture using FastAPI, SQLAlchemy (async), PostgreSQL, Docker, and container-based deployment.

---

 Features

- Book Management – Create, read, update, and delete books
- Review Management – Add and retrieve user reviews
- AI-Generated Summaries – Uses an external AI API to generate summaries for stored books
- Async Architecture – Ensures scalability and fast responses using async FastAPI + SQLAlchemy
- PostgreSQL Database – Fully managed using SQLAlchemy ORM and Alembic migrations
- Dockerized Application – Ready for local development and production deployment
- JWT-based Authentication – Secure access to protected endpoints
- Unit Tests – Built using Pytest + pytest-asyncio

---

 Project Structure

```
project/
│── app/
│   ├── main.py
│   ├── models/
│   ├── schemas/
│   ├── api/
│   ├── core/
│   ├── services/
│   └── database.py
│── tests/
│── alembic/
│── requirements.txt
│── Dockerfile
│── docker-compose.yml
│── README.md
```

---

 Technology Stack

| Component | Technology |
|----------|------------|
| Backend Framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy (Async) |
| Auth | JWT (python-jose) |
| API Client | httpx |
| Containerization | Docker & Docker Compose |
| Testing | Pytest + pytest-asyncio |

---

 Installation & Setup

 1️.Clone the Repository
```bash
git clone <repo-url>
cd project
```

 2️.Create Virtual Environment (Optional)
```bash
python3 -m venv venv
source venv/bin/activate
```

 3️.Install Dependencies
```bash
pip install -r requirements.txt
```

---

 Run with Docker

The project includes a full Docker setup.

 1️.Build & Run Containers
```bash
docker-compose up --build
```

 2️.Services Started
- FastAPI app → `http://localhost:8000`
- PostgreSQL database → `localhost:5432`

---

 Running the Application (Without Docker)
```
uvicorn app.main:app --reload
```

Application runs at:  
- http://localhost:8000

Swagger docs available at:  
- http://localhost:8000/docs

---

 🧪 Running Tests
```bash
pytest -v
```

---

 Database Migrations (Alembic)

 Create Migration
```bash
alembic revision --autogenerate -m "Initial migration"
```

 Apply Migration
```bash
alembic upgrade head
```

---

 Authentication
The system uses JWT authentication.

 Steps:
1. User logs in and receives a JWT access token
2. Token must be passed in `Authorization: Bearer <token>` for protected routes

Example:
```bash
curl -H "Authorization: Bearer <token>" http://localhost:8000/books
```

---


The application integrates with an external AI service to generate book summaries.

Workflow:
1. User submits a book
2. Background task triggers AI API call
3. Summary is stored in database

---

 Environment Variables

Create a `.env` file:
```
DATABASE_URL=postgresql+asyncpg://postgres:password@db:5432/books_db
SECRET_KEY=your-secret-key
AI_API_KEY=<your-ai-service-key>
AI_API_URL=<ai-service-url>
```

---

 Docker Setup

 Dockerfile
Defines the application container with FastAPI, dependencies, and Uvicorn.

 docker-compose.yml
- App service (FastAPI)
- PostgreSQL database
- Network configuration

---

 API Endpoints Overview

 Books
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /books | Create a new book |
| GET | /books | Get list of books |
| GET | /books/{id} | Get a book by ID |
| PUT | /books/{id} | Update a book |
| DELETE | /books/{id} | Delete a book |

 Reviews
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /reviews | Add a review to a book |
| GET | /books/{id}/reviews | Get book reviews |

 AI Summary
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /books/{id}/summary | Get AI-generated summary |

---

 Development Notes
- Follow asynchronous patterns throughout the project
- Keep services separate from API layer
- Write unit tests for API routes and services
- Maintain clean, modular architecture

---

 Contributing
1. Fork the project
2. Create your feature branch
3. Commit changes
4. Open a pull request


---

 Contact
For issues or improvements, feel free to reachout to me at ankit.tiwari.official.jan10@gmail.com!
