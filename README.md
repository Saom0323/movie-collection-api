# Movie Collection API

A REST API for managing a movie collection, built with FastAPI. Movies are stored in a SQLite database, and all request data is validated with Pydantic.

Phitron Module 8, Assignment 01.

## Setup

Requires Python 3.10 or newer.

```bash
git clone https://github.com/Saom0323/movie-collection-api.git
cd movie-collection-api
python -m venv venv
```

Activate the virtual environment:

```bash
venv\Scripts\activate           # Windows (PowerShell or CMD)
source venv/Scripts/activate    # Windows (Git Bash)
source venv/bin/activate        # macOS / Linux
```

Install the dependencies and start the server:

```bash
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

The API runs at http://127.0.0.1:8000, with interactive docs at http://127.0.0.1:8000/docs. The `movies.db` file and the `movies` table are created automatically on startup.

## Endpoints

| Method | Endpoint | Description | Success | Error |
|---|---|---|---|---|
| GET | `/movies` | Get all movies | 200 | |
| GET | `/movies/{movie_id}` | Get one movie | 200 | 404 if not found |
| POST | `/create_movies` | Add a movie | 201 | 400 if the `movie_id` already exists |
| PUT | `/movies/{movie_id}` | Update a movie | 200 | 404 if not found |
| DELETE | `/movies/{movie_id}` | Delete a movie | 200 | 404 if not found |
| GET | `/movies/sort` | Get all movies, sorted | 200 | |

Invalid input returns 422.

### Sorting

| Query parameter | Allowed values | Default |
|---|---|---|
| `sort_by` | `duration`, `rating` | `rating` |
| `order` | `asc`, `desc` | `desc` |

Example: `/movies/sort?sort_by=duration&order=asc`

## Movie fields

| Field | Type | Rules |
|---|---|---|
| `movie_id` | int | Primary key, sent by the client |
| `title` | str | Cannot be empty |
| `director` | str | Cannot be empty |
| `genre` | str | `action`, `comedy`, `drama` or `thriller` |
| `duration` | int | Minutes, greater than 0 |
| `rating` | float | 0 to 5, inclusive |

All fields are required. For PUT, leave `movie_id` out of the body, since it comes from the path.

Example body for `POST /create_movies`:

```json
{
  "movie_id": 1,
  "title": "Inception",
  "director": "Christopher Nolan",
  "genre": "thriller",
  "duration": 148,
  "rating": 4.8
}
```

## Project structure

| File | Purpose |
|---|---|
| `main.py` | FastAPI app and endpoints |
| `models.py` | Pydantic models |
| `database.py` | SQLite connection and table creation |
| `requirements.txt` | Dependencies |
