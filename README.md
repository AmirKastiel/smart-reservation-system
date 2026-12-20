# 🍽️ Smart Reservation System

A backend system for managing restaurant reservations, built with **FastAPI** and Python.

The goal is to help restaurants manage tables, prevent double bookings, and allocate the best available table for each reservation automatically.

## 💡 Why This Project?

As a former restaurant shift manager, I experienced firsthand the challenges of managing reservations:
double bookings, poorly utilized tables, and long waiting lists during peak hours.
This project is my attempt to solve these real-world problems with clean, well-tested backend code.

## 🛠️ Tech Stack

**Current:**
- Python 3
- FastAPI
- Uvicorn
- Pydantic (data validation)

**Planned:**
- PostgreSQL + SQLAlchemy + Alembic
- JWT authentication
- Redis
- Pytest
- Docker
- GitHub Actions (CI/CD)
- AWS

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Git

### Installation

```bash
# Clone the repository
git clone https://github.com/AmirKastiel/smart-reservation-system.git
cd smart-reservation-system

# Create and activate a virtual environment (Windows)
python -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Run the Server

```bash
uvicorn app.main:app --reload
```

Then open:
- API: http://127.0.0.1:8000
- Interactive docs (Swagger UI): http://127.0.0.1:8000/docs

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| GET | `/health` | Service health check |
| GET | `/tables/{table_id}` | Get a table by ID (placeholder) |
| GET | `/reservations/{guest_count}` | Validate guest count, 1-20 (placeholder) |

## 🗺️ Roadmap

- [x] Basic FastAPI server with health check
- [x] Path parameter validation
- [ ] Layered project structure (routers, schemas, services)
- [ ] PostgreSQL database with SQLAlchemy and Alembic migrations
- [ ] Table and reservation management (CRUD)
- [ ] User registration and login with JWT
- [ ] Role-based access (customers and admins)
- [ ] Availability check by date and time
- [ ] Optimal table allocation algorithm
- [ ] Double-booking prevention with transactions and locks
- [ ] Waiting list
- [ ] Notifications and statistics
- [ ] Automated tests with Pytest
- [ ] Docker support
- [ ] CI/CD with GitHub Actions
- [ ] Deployment to AWS