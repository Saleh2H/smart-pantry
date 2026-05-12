# Smart Pantry & Recipe Backend

A clean, resume-quality FastAPI backend where users will eventually manage pantry items, save recipes, and receive recipe suggestions based on ingredients they already have.

## Tech Stack

- Python
- FastAPI
- SQLModel
- SQLite
- Pytest
- Jinja2 templates, planned for a simple Persian/Farsi RTL frontend

## Current Phase

Phase 3: Pantry items API.

This phase includes the initial FastAPI app, SQLite database configuration, SQLModel engine/session setup, a basic health check endpoint, user registration, user login, JWT-protected current-user access, and authenticated pantry item management.

## Run Locally

1. Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Start the development server:

```bash
uvicorn app.main:app --reload
```

4. Open the health check endpoint:

```text
http://127.0.0.1:8000/health
```

Expected response:

```json
{
  "status": "ok",
  "project": "Smart Pantry API"
}
```

## Auth Endpoints

### Register

```http
POST /auth/register
```

Example request:

```json
{
  "email": "user@example.com",
  "username": "saleh",
  "password": "strong-password"
}
```

The response returns the user's public fields. It does not return the hashed password.

### Login

```http
POST /auth/login
```

Example request:

```json
{
  "email": "user@example.com",
  "password": "strong-password"
}
```

Example response:

```json
{
  "access_token": "your.jwt.token",
  "token_type": "bearer"
}
```

### Current User

```http
GET /auth/me
```

Send the token in the `Authorization` header:

```http
Authorization: Bearer your.jwt.token
```

## Pantry Endpoints

All pantry endpoints require a JWT token:

```http
Authorization: Bearer your.jwt.token
```

### Create Pantry Item

```http
POST /pantry/items
```

Example request:

```json
{
  "name": "rice",
  "quantity": 1.5,
  "unit": "kg",
  "expiry_date": "2026-06-01"
}
```

`expiry_date` is optional. Use `null` or leave it out when an item does not have an expiry date.

### List Pantry Items

```http
GET /pantry/items
```

Filter by name:

```http
GET /pantry/items?name=rice
```

### Get One Pantry Item

```http
GET /pantry/items/{item_id}
```

### Update Pantry Item

```http
PATCH /pantry/items/{item_id}
```

Example request:

```json
{
  "quantity": 2,
  "unit": "kg"
}
```

PATCH supports partial updates, so you only send the fields you want to change.

### Delete Pantry Item

```http
DELETE /pantry/items/{item_id}
```

### Expiring Soon

```http
GET /pantry/expiring-soon?days=7
```

This returns the current user's pantry items with an expiry date between today and today plus the requested number of days.

## Frontend Language Plan

The final frontend will use Persian/Farsi user-facing text with right-to-left layout support using `lang="fa"` and `dir="rtl"` in the base HTML template. API field names remain English, while user-facing frontend messages should be Persian/Farsi where reasonable.
