Backend API Demo (FastAPI + PostgreSQL)

This folder contains a simple backend API demo built with FastAPI and PostgreSQL, created to showcase my current backend
development skills and coding fundamentals.

The focus of this backend is clarity, structure, and best practices, rather than advanced abstractions or over-engineering.

 Backend Purpose

This backend is designed to demonstrate:

- How I structure a small backend project
- How I connect and interact with a PostgreSQL database
- How I organize SQL logic separately from API logic
- How I manage configuration using environment variables
- How I build and expose REST API endpoints

At this stage, the goal is to strengthen core coding skills and backend fundamentals through hands-on implementation.

 Tech Stack

- Python 3
- FastAPI
- PostgreSQL
- psycopg2-binary
- python-dotenv
- Uvicorn

Backend Structure

backend/
    main.py               FastAPI app and API endpoints
    database_conn.py      Database connection using environment variables
    db_queries.py         SQL queries (SELECT / INSERT)
    create_table.py       Script to create database tables
    requirements.txt
    .env.example          Environment variable template
    README.md

Design Approach
This backend is intentionally kept:

    - Simple to read and understand
    - Database logic separated from API logic

As I continue learning, this backend may be refactored and expanded.

Relation to Frontend

    -This backend is intended to be consumed by a frontend layer located in the /web folder at the root of the repository.
    -The frontend is currently under construction, and this backend serves as the foundation for future full-stack integration.

Running the Backend Locally

    pip install -r requirements.txt
    python -m uvicorn main:app --reload
    Make sure to create a .env file based on .env.example before running the server.

