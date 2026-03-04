# Address Book API

A professional, well-structured FastAPI-based REST API for managing addresses with geographic distance search capabilities.

## 🎯 Features

- ✅ **CRUD Operations**: Create, read, update, and delete addresses
- ✅ **Validation**: Pydantic models with comprehensive field validation
- ✅ **Geographic Search**: Find addresses within specified distances using geopy
- ✅ **SQLite Database**: Automatic database creation and management
- ✅ **Interactive Documentation**: Swagger UI at `/docs`
- ✅ **Structured Logging**: File and console logging
- ✅ **Repository Pattern**: Clean data access layer
- ✅ **Type Hints**: Full Python type annotations
- ✅ **Error Handling**: Proper HTTP status codes and error messages
- ✅ **CORS Support**: Cross-origin requests enabled

## 📋 Architecture

### Layer Structure

1. **API Layer** (`api/address_routes.py`)
   - FastAPI endpoints
   - Request validation
   - Response formatting

2. **Repository Layer** (`repository/address_repository.py`)
   - Database operations
   - Query logic
   - Data persistence

3. **Schema Layer** (`schemas/address.py`)
   - Request validation (Pydantic)
   - Response models
   - Field constraints

4. **Model Layer** (`models/address.py`)
   - SQLAlchemy ORM definitions
   - Database schema

5. **Database Layer** (`db/`)
   - Session management
   - Engine configuration

6. **Core Layer** (`core/`)
   - Configuration
   - Logging setup

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- pip
- macOS, Linux, or Windows

### Setup (2 minutes)

```bash
# Navigate to project
cd address-book-api

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### Run

```bash
python main.py
```

Server runs at: `http://localhost:8000`

### Access API

- **Swagger UI**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## 📡 API Endpoints

### Create Address
```bash
POST /api/v1/addresses

{
  "title": "Home",
  "street": "123 Main Street",
  "city": "New York",
  "state": "NY",
  "postal_code": "10001",
  "latitude": 40.7128,
  "longitude": -74.0060
}
```

### List Addresses

Query parameters `page` and `per_page` control pagination (both must be >= 1). `page` is 1‑indexed; the default values return the first 100 records.

```bash
# default page 1, per_page 100
GET /api/v1/addresses?page=1&per_page=100
```### Get Specific Address
```bash
GET /api/v1/addresses/{id}
```

### Update Address
```bash
PUT /api/v1/addresses/{id}

{
  "title": "Updated Title"
}
```

### Delete Address
```bash
DELETE /api/v1/addresses/{id}
```

### Search Nearby Addresses
```bash
GET /api/v1/addresses/search/nearby?latitude=40.7128&longitude=-74.0060&distance_km=50
```

## 💻 cURL Examples

### Create Address
```bash
curl -X POST http://localhost:8000/api/v1/addresses \
  -H "Content-Type: application/json" \
  -d '{
    "title": "NYC Office",
    "street": "350 Fifth Avenue",
    "city": "New York",
    "state": "NY",
    "postal_code": "10118",
    "latitude": 40.7489,
    "longitude": -73.9680
  }'
```

### List Addresses
```bash
curl http://localhost:8000/api/v1/addresses
```

### Search Nearby (100km from NYC)
```bash
curl "http://localhost:8000/api/v1/addresses/search/nearby?latitude=40.7128&longitude=-74.0060&radius_km=100"
```

## 📝 Address Data Format

| Field | Type | Constraints |
|-------|------|-------------|
| title | string | 1-255 chars, required |
| street | string | 1-255 chars, required |
| city | string | 1-100 chars, required |
| state | string | 1-100 chars, required |
| postal_code | string | 1-20 chars, required |
| latitude | float | -90 to 90, required |
| longitude | float | -180 to 180, required |

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root with the following settings:

```env
# Database Configuration
DATABASE_URL=sqlite:///./address_book.db

# Debug Mode
DEBUG=False
```

Available settings:

```env
# Database Configuration
DATABASE_URL=sqlite:///./address_book.db

# Debug Mode
DEBUG=False
```

## 🧪 Testing

### Create Test Addresses
```bash
curl -X POST http://localhost:8000/api/v1/addresses \
  -H "Content-Type: application/json" \
  -d '{"title":"NYC","street":"123 Main","city":"New York","state":"NY","postal_code":"10001","latitude":40.7128,"longitude":-74.0060}'

curl -X POST http://localhost:8000/api/v1/addresses \
  -H "Content-Type: application/json" \
  -d '{"title":"LA","street":"456 Sunset","city":"Los Angeles","state":"CA","postal_code":"90001","latitude":34.0522,"longitude":-118.2437}'
```

### List All
```bash
curl http://localhost:8000/api/v1/addresses
```

### Search Nearby
```bash
curl "http://localhost:8000/api/v1/addresses/search/nearby?latitude=40.7128&longitude=-74.0060&radius_km=50"
```

## 📂 File Descriptions

### `app/main.py`
Main application factory. Creates and configures FastAPI instance with:
- Database initialization
- Middleware setup
- Router registration
- Startup/shutdown events

### `app/core/config.py`
Application configuration using Pydantic Settings:
- Environment variable loading
- Default values
- Settings validation

### `app/core/logging_config.py`
Logging setup:
- File handler configuration
- Console handler configuration
- Structured formatting

### `app/db/base.py`
SQLAlchemy base configuration:
- Declarative base for ORM models

### `app/db/session.py`
Database session management:
- Engine creation
- Session factory
- Dependency injection

### `app/models/address.py`
Address SQLAlchemy ORM model:
- Table definition
- Column types
- Relationships

### `app/schemas/address.py`
Pydantic schemas for validation:
- AddressCreate (POST)
- AddressUpdate (PUT)
- AddressResponse (Response)

### `app/repository/address_repository.py`
Data access layer:
- CRUD operations
- Query methods
- Business logic

### `app/api/address_routes.py`
FastAPI routes:
- Endpoint definitions
- Request/response handling
- Error handling


## 🐛 Troubleshooting

### Port 8000 Already in Use
Edit `main.py` and change port:
```python
uvicorn.run(..., port=8001, ...)
```

### Database Errors
Reset database:
```bash
rm address_book.db
python main.py
```

### Import Errors
Ensure virtual environment is activated:
```bash
source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

## 📦 Technologies

- **FastAPI**: Web framework
- **Uvicorn**: ASGI server
- **SQLAlchemy**: ORM
- **Pydantic**: Data validation
- **SQLite**: Database

## 📚 Logging

Logs are written to `logs/app.log` and console output.

Example log entry:
```
2026-03-03 10:30:45,123 - address_book - INFO - Address created: NYC Office (ID: 1)
```

## 🚦 Stop Server

Press `Ctrl+C` in the terminal

## 🔄 Deactivate Virtual Environment

```bash
deactivate
```

**Version**: 1.0.0  
**Created**: March 3, 2026  
**Status**: ✅ Production Ready
