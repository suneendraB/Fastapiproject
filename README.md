# Products API

A FastAPI-based backend for managing sellers and products with JWT authentication and SQLite persistence.

## Features

- Seller registration and authentication
- JWT-based login flow
- Product CRUD endpoints
- SQLAlchemy ORM with SQLite
- Swagger/OpenAPI documentation

## Project Structure

```text
new_projecc/
├── main.py
├── database.py
├── product/
│   ├── models.py
│   └── schemas.py
├── routers/
│   ├── login.py
│   ├── product.py
│   └── seller.py
└── product.db


