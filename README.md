# FastAPI URL Shortener

A production-ready, performant, and robust URL shortener API built with **FastAPI** and **PostgreSQL**.

This project provides a simple yet effective service for converting long URLs into short, easy-to-share links, with automatic redirection. It includes built-in Swagger UI documentation that has been specially configured to handle CORS limitations when testing redirect endpoints.

## 🚀 Features

- **Robust URL Shortening**: Generates collision-resistant 6-character alphanumeric short codes.
- **Fast Redirection**: HTTP 307 Temporary Redirects for quick navigation to original URLs.
- **CORS-Safe Swagger UI Testing**: Intelligently detects requests from Swagger UI (via the `Accept: application/json` header) and returns the destination URL as a JSON payload instead of a redirect, bypassing browser CORS errors during testing.
- **Data Validation**: Strict request and response validation using Pydantic.
- **Relational Database**: Persistent storage using PostgreSQL via SQLAlchemy ORM.
- **Interactive Documentation**: Auto-generated OpenAPI specs available via Swagger UI and ReDoc.

## 🛠️ Tech Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/) - High performance, easy to learn, fast to code, ready for production.
- **Server**: [Uvicorn](https://www.uvicorn.org/) - Lightning-fast ASGI server.
- **Database**: [PostgreSQL](https://www.postgresql.org/) - Advanced open source relational database.
- **ORM**: [SQLAlchemy](https://www.sqlalchemy.org/) - Database toolkit and Object-Relational Mapper.
- **Validation**: [Pydantic](https://docs.pydantic.dev/) - Data validation using Python type hints.

## 📁 Project Architecture

The application is structured using modular components for scalability and maintainability:

```
LOBB_assessment/
├── app/
│   ├── __init__.py      # Package initialization
│   ├── main.py          # Application factory, endpoints, and CORS logic
│   ├── database.py      # Database engine, connection pooling, and session management
│   ├── models.py        # SQLAlchemy ORM models (Database schema)
│   ├── schemas.py       # Pydantic models for API request/response validation
│   ├── crud.py          # Create, Read, Update, Delete database operations
│   └── utils.py         # Helper functions (e.g., short code generator)
├── .env                 # Environment variables (Database URL)
├── .env.example         # Template for environment variables
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

## ⚙️ Prerequisites

Before you begin, ensure you have the following installed:
- **Python 3.10** or higher
- **PostgreSQL** running locally or remotely

## 🚦 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/iam-anilsolanki/Shorter_url.git
cd Shorter_url
```

### 2. Set Up a Virtual Environment

It is recommended to use a virtual environment to manage dependencies:

```bash
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Database Configuration

1. Refer the example environment file:
   ```
   env_example.txt
   ```
2. Open `.env` and update the `DATABASE_URL` with your PostgreSQL credentials:
   ```env
   DATABASE_URL=postgresql://username:password@localhost:5432/urlshortener
   ```
3. Create the database in PostgreSQL:
   ```bash
   psql -U postgres -c "CREATE DATABASE urlshortener;"
   ```
   *(Note: The application will automatically create the required tables when it starts.)*

### 5. Start the Server

Run the FastAPI application using Uvicorn with hot-reloading enabled:

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

The API is now running at `http://127.0.0.1:8000`.

## 📖 API Usage & Examples

### 1. Shorten a URL
Accepts a long URL and generates a short code.

- **Endpoint:** `POST /shorten`
- **Request Body:**
  ```json
  {
    "url": "https://www.google.com/search?q=fastapi"
  }
  ```
- **Example cURL:**
  ```bash
  curl -X POST http://127.0.0.1:8000/shorten \
    -H "Content-Type: application/json" \
    -d '{"url": "https://www.google.com/search?q=fastapi"}'
  ```
- **Success Response (201 Created):**
  ```json
  {
    "short_url": "http://127.0.0.1:8000/xY7kP2"
  }
  ```

### 2. Redirect to Original URL
Visits to the short URL will redirect the client to the original destination.

- **Endpoint:** `GET /{short_code}`
- **Example Usage (Browser or cURL):**
  ```bash
  curl -L http://127.0.0.1:8000/xY7kP2
  ```
  *(The `-L` flag tells cURL to follow the HTTP 307 redirect)*

**Note on Swagger UI Testing:** 
When testing the `GET /{short_code}` endpoint directly within the Swagger UI (`/docs`), the API will detect the `Accept: application/json` header and return a 200 OK JSON response containing the original URL. This intentional behavior prevents CORS failures caused by the browser's `fetch()` API attempting to follow cross-origin redirects from within the documentation interface.

- **Response in Swagger UI (200 OK):**
  ```json
  {
    "original_url": "https://www.google.com/search?q=fastapi"
  }
  ```

### 3. Handle Invalid Codes
Attempting to access a non-existent short code returns a clear error.

- **Example cURL:**
  ```bash
  curl http://127.0.0.1:8000/invalid1
  ```
- **Error Response (404 Not Found):**
  ```json
  {
    "detail": "Short URL not found"
  }
  ```

## 🔍 Interactive API Documentation

FastAPI automatically generates interactive API documentation. Once the server is running, you can explore and test the endpoints directly from your browser:

- **Swagger UI (Interactive):** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc (Alternative format):** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)
