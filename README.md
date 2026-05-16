# Smart Pantry & Recipe Backend

A clean, resume-quality FastAPI backend where users will eventually manage pantry items, save recipes, and receive recipe suggestions based on ingredients they already have.

## Tech Stack

- Python
- FastAPI
- SQLModel
- SQLite
- Pytest
- React + Vite
- Plain CSS
- Persian/Farsi RTL frontend

## Current Phase

Phase 9: Connect React frontend to FastAPI backend.

This phase includes the initial FastAPI app, SQLite database configuration, SQLModel engine/session setup, a basic health check endpoint, user registration, user login, JWT-protected current-user access, authenticated pantry item management, recipe management with recipe ingredients, default seed recipes, recipe matching based on pantry items, beginner-friendly backend tests, and a connected React + Vite frontend.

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

## Run Tests

Install dependencies first:

```bash
pip install -r requirements.txt
```

Run the test suite:

```bash
pytest
```

The tests use a separate temporary SQLite database created by Pytest, so they do not write to `smart_pantry.db`.

Current test coverage includes:

- Health endpoint
- User registration, login, current user, and invalid login
- Pantry item create, list, protected access, update, and delete
- Recipe matching service behavior

## Frontend Setup

The frontend lives in the `frontend/` folder and is built with React + Vite. The interface is planned as Persian/Farsi with right-to-left layout support.

Install frontend dependencies:

```bash
cd frontend
npm install
```

Run the frontend development server:

```bash
npm run dev
```

By default, Vite serves the frontend at:

```text
http://localhost:5173
```

During development, run the backend and frontend in separate terminals:

```bash
uvicorn app.main:app --reload
```

```bash
cd frontend
npm run dev
```

The frontend API helper uses this backend URL:

```text
http://127.0.0.1:8000
```

### Frontend Features

- Persian/Farsi RTL interface
- Register and login connected to FastAPI
- JWT access token stored in `localStorage`
- Protected dashboard, pantry, recipes, and matches pages
- Pantry item list, create, edit, delete, and expiring-soon display
- Recipe list, create, and delete for user-created recipes
- Recipe matching page with cookable and minimum-match filters

### CORS

The backend allows the React development server origin:

```text
http://localhost:5173
```

This lets the browser call the FastAPI backend during local development.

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

## Recipe Endpoints

All recipe endpoints require a JWT token:

```http
Authorization: Bearer your.jwt.token
```

Logged-in users can see seed recipes and their own recipes. Seed recipes have no `user_id`. User-created recipes are linked to the creator's `user_id`.

## Seed Recipes

The app loads default recipes during startup after database tables are created. These recipes are available to every logged-in user because their `user_id` is `null`.

Current seed recipes:

- Tomato Pasta
- Egg Fried Rice
- Chicken Salad
- Vegetable Soup
- Pancakes
- Tuna Sandwich
- Garlic Rice
- Omelette

The seed function checks whether each default recipe already exists with `user_id = null` before inserting it, so restarting the app does not create duplicates.

### Create Recipe

```http
POST /recipes
```

Example request:

```json
{
  "title": "Tomato Pasta",
  "description": "Simple pasta with tomato sauce.",
  "instructions": "Boil pasta. Cook tomato sauce. Mix and serve.",
  "prep_time_minutes": 25,
  "ingredients": [
    {
      "name": "pasta",
      "quantity_required": 200,
      "unit": "g"
    },
    {
      "name": "tomato",
      "quantity_required": 2,
      "unit": "piece"
    }
  ]
}
```

### List Recipes

```http
GET /recipes
```

Filter by title:

```http
GET /recipes?title=pasta
```

### Match Recipes From Pantry

```http
GET /recipes/match
```

This compares visible recipes against the current user's pantry items and returns recipes the user can cook or almost cook.

Optional filters:

```http
GET /recipes/match?only_cookable=true
GET /recipes/match?min_match=70
GET /recipes/match?only_cookable=true&min_match=70
```

Example response:

```json
[
  {
    "recipe_id": 1,
    "title": "Omelette",
    "match_percentage": 50,
    "can_cook": false,
    "available_ingredients": [
      {
        "name": "egg",
        "required": 2,
        "available": 2,
        "unit": "piece"
      }
    ],
    "missing_ingredients": [
      {
        "name": "tomato",
        "required": 1,
        "available": 0,
        "unit": "piece"
      }
    ]
  }
]
```

Matching is case-insensitive by ingredient name. Quantities are compared only when units match exactly after simple lowercase normalization.

### Get One Recipe

```http
GET /recipes/{recipe_id}
```

### Update Recipe

```http
PATCH /recipes/{recipe_id}
```

Example request:

```json
{
  "prep_time_minutes": 30
}
```

Users can only update their own recipes, not seed recipes or another user's recipes.

### Delete Recipe

```http
DELETE /recipes/{recipe_id}
```

Deleting a recipe also deletes its ingredient rows.

## Frontend Plan

The frontend is built with React and Vite. It uses Persian/Farsi user-facing text with right-to-left layout support. API field names and endpoint paths remain English, while user-facing frontend messages are Persian/Farsi where reasonable.
