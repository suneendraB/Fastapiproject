# Products API

A FastAPI-based backend for managing sellers and products with JWT authentication and SQLite persistence.

## Features

- Seller registration and authentication
- JWT-based login flow
- Product CRUD endpoints
- SQLAlchemy ORM with SQLite
- Swagger/OpenAPI documentation

## Project Structure

# folder structure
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

# Tech Stack Used
Python 3.14
FastAPI
SQLAlchemy
Pydantic
Passlib
Python-JOSE
SQLite


# Installation
# Clone the repository:
  git clone <repository-url>
  cd new_projecc

Create and activate a virtual environment:
  python -m venv env
  env\Scripts\activate
Install dependencies:
  pip install fastapi uvicorn sqlalchemy pydantic passlib python-jose python-multipart bcrypt
Running the Application
  Start the server with:
  uvicorn main:app --reload

The API documentation will be available at:

Swagger UI: http://127.0.0.1:8000/documentation
OpenAPI JSON: http://127.0.0.1:8000/openapi.json
Authentication
The project uses OAuth2 password flow with JWT.


API Modules
Sellers
Manage seller-related operations.

Products
Manage product data such as:

name
description
price
seller association
Login
Handles authentication and token generation.

Database
The application uses SQLite with the database file
product.db



