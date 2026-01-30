# Backend API Web Demo

Simple backend demo built with **FastAPI** and **PostgreSQL**, created to showcase backend fundamentals:
database connections, SQL queries, REST endpoints, and environment variable management.

This project is intentionally kept **simple and readable**, focusing on clarity and best practices rather than over-engineering.

---

## 🚀 Tech Stack

- Python 3
- FastAPI
- PostgreSQL
- psycopg2-binary
- python-dotenv
- Uvicorn

---

## 📁 Project Structure

backend/
│
├── main.py # FastAPI app and endpoints
├── database_conn.py # Database connection (env-based)
├── db_queries.py # SQL queries (SELECT / INSERT)
├── create_table.py # Script to create DB tables
├── requirements.txt
├── .env.example
└── README.md