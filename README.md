# Smart Pantry & Recipe Backend

Smart Pantry is a full-stack pantry and recipe matching application. Users can register, log in, manage pantry inventory, track expiring items, create recipes, browse default recipes, and receive recipe suggestions based on ingredients they already have.

The backend is built with FastAPI and SQLModel. The frontend is built with React + Vite and uses a Persian/Farsi right-to-left interface.

## Why This Project Exists

This project is designed as a resume-quality backend-focused portfolio project with a practical full-stack UI. It demonstrates authentication, user-owned data, relational modeling, CRUD APIs, seed data, testing, and a custom recipe matching feature.

## Features

### Backend

- JWT authentication with register, login, and current-user endpoints
- User-owned pantry items
- Pantry item CRUD with quantity, unit, and optional expiry date
- Expiring-soon pantry endpoint
- Recipe CRUD with nested recipe ingredients
- Default seed recipes available to all users
- Recipe matching based on pantry ingredients
- Missing ingredient calculation
- SQLite database with SQLModel
- Pytest test suite using a separate temporary test database

### Frontend

- React + Vite frontend in `frontend/`
- Persian/Farsi user-facing text
- Right-to-left layout
- Register and login connected to FastAPI
- JWT stored in `localStorage`
- Protected dashboard, pantry, recipes, and matches pages
- Pantry create, list, update, delete, and expiring-soon display
- Recipe list, create, and delete for user-created recipes
- Recipe match filtering by cookable status and minimum match percentage

## Tech Stack

- Python
- FastAPI
- SQLModel
- SQLite
- JWT authentication
- Pytest
- React
- Vite
- Plain CSS

## Project Structure

```text
smart-pantry/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── config.py
│   ├── seed.py
│   ├── models/
│   ├── schemas/
│   ├── routers/
│   └── services/
├── tests/
├── frontend/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
├── README.md
├── requirements.txt
└── .gitignore
```

## Database Models

- `User`: stores account data, including email, username, hashed password, and creation time.
- `PantryItem`: stores pantry items owned by a user, including name, quantity, unit, optional expiry date, and timestamps.
- `Recipe`: stores default and user-created recipes. Default seed recipes have `user_id = null`; user-created recipes belong to a specific user.
- `RecipeIngredient`: stores the ingredients required by each recipe.

## API Overview

### Health

```http
GET /health
```

Example response:

```json
{
  "status": "ok",
  "project": "Smart Pantry API"
}
```

### Auth

```http
POST /auth/register
POST /auth/login
POST /auth/token
GET /auth/me
```

Register request:

```json
{
  "email": "user@example.com",
  "username": "saleh",
  "password": "strong-password"
}
```

Login request:

```json
{
  "email": "user@example.com",
  "password": "strong-password"
}
```

Login response:

```json
{
  "access_token": "your.jwt.token",
  "token_type": "bearer"
}
```

Protected routes require:

```http
Authorization: Bearer your.jwt.token
```

### Pantry

```http
POST /pantry/items
GET /pantry/items
GET /pantry/items?name=rice
GET /pantry/items/{item_id}
PATCH /pantry/items/{item_id}
DELETE /pantry/items/{item_id}
GET /pantry/expiring-soon?days=7
```

Create pantry item request:

```json
{
  "name": "rice",
  "quantity": 1.5,
  "unit": "kg",
  "expiry_date": "2026-06-01"
}
```

### Recipes

```http
POST /recipes
GET /recipes
GET /recipes?title=pasta
GET /recipes/{recipe_id}
PATCH /recipes/{recipe_id}
DELETE /recipes/{recipe_id}
```

Create recipe request:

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

### Recipe Matching

```http
GET /recipes/match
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

## Recipe Matching Logic

The matcher compares each visible recipe against the current user's pantry.

For each required ingredient:

- Ingredient names are compared case-insensitively.
- Units must match exactly after lowercase normalization.
- If the pantry quantity is enough, the ingredient is marked available.
- If the ingredient is missing or quantity is too low, it is added to `missing_ingredients`.

The app then calculates `match_percentage` and sets `can_cook` to `true` only when all required ingredients are available.

Current limitation: the matcher does not yet handle synonyms, plural forms, fuzzy matching, or unit conversion.

## Seed Recipes

The app loads default recipes during startup after database tables are created. These recipes have `user_id = null`, so every logged-in user can see them.

Current seed recipes:

- Tomato Pasta
- Egg Fried Rice
- Chicken Salad
- Vegetable Soup
- Pancakes
- Tuna Sandwich
- Garlic Rice
- Omelette

The seed function checks for each default recipe by title and `user_id = null`, so restarting the app does not duplicate seed data.

## Persian/Farsi RTL UI

The frontend uses Persian/Farsi for user-facing labels, navigation, buttons, and messages. The HTML document uses:

```html
<html lang="fa" dir="rtl">
```

Code identifiers, API paths, database fields, and function names remain in English.

## Run Backend

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install backend dependencies:

```bash
pip install -r requirements.txt
```

Start FastAPI:

```bash
uvicorn app.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Swagger docs:

```text
http://127.0.0.1:8000/docs
```

## Run Frontend

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

The frontend API helper calls:

```text
http://127.0.0.1:8000
```

The backend includes CORS configuration for:

```text
http://localhost:5173
```

## Run Tests

```bash
pytest
```

The tests use a separate temporary SQLite database, so they do not modify `smart_pantry.db`.

Current test coverage:

- Health endpoint
- Registration, login, current user, and invalid login
- Pantry create, list, protected access, update, and delete
- Recipe matching service behavior

## Screenshots

Screenshots can be added here after the final UI polish.

Suggested screenshots:

- Persian RTL dashboard
- Pantry management page
- Recipe list page
- Recipe matching results page

## Future Improvements

- Barcode scanning or importing pantry items
- Smarter ingredient matching
- Unit conversion, such as grams to kilograms
- AI recipe suggestions
- Email reminders for expiring items
- Docker support
- PostgreSQL support
- Deployment

## Resume Bullets

- Built a full-stack Smart Pantry and Recipe Matching application using FastAPI, SQLModel, SQLite, JWT authentication, and React, enabling users to manage pantry inventory, track expiring items, create recipes, and receive recipe suggestions based on available ingredients with missing-ingredient analysis.
- Designed a Persian/Farsi right-to-left React interface connected to a FastAPI REST API, implementing JWT-based authentication, protected routes, pantry management, recipe browsing, and recipe match filtering.

## Why This Is Resume-Worthy

This project shows more than simple CRUD. It includes user authentication, user-owned resources, relational data modeling, protected frontend routes, a custom matching algorithm, seed data, tests, and a localized RTL frontend. Those pieces make it easy to discuss architecture, API design, data ownership, testing, and product thinking in an interview.
