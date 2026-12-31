import sqlite3
from contextlib import asynccontextmanager
from typing import Annotated, Literal

from fastapi import FastAPI, HTTPException, Path

from database import create_table, get_db
from models import MAX_INT, Movie, MovieCreate, MovieUpdate


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_table()  # runs once when the application starts
    yield


app = FastAPI(title="Movie Collection API", lifespan=lifespan)

MovieId = Annotated[int, Path(ge=-MAX_INT, le=MAX_INT)]


def not_found(movie_id: int) -> HTTPException:
    return HTTPException(status_code=404, detail=f"Movie with id {movie_id} not found")


# 1. Get all movies
@app.get("/movies", response_model=list[Movie])
def get_movies():
    with get_db() as conn:
        rows = conn.execute("SELECT * FROM movies").fetchall()
    return [dict(row) for row in rows]


# 6. Get sorted movies
# This must stay above /movies/{movie_id}, otherwise "sort" is read as a movie_id.
@app.get("/movies/sort", response_model=list[Movie])
def sort_movies(
    sort_by: Literal["duration", "rating"] = "rating",
    order: Literal["asc", "desc"] = "desc",
):
    # Column names cannot be passed with "?", but Literal only allows safe values here.
    with get_db() as conn:
        rows = conn.execute(
            f"SELECT * FROM movies ORDER BY {sort_by} {order}, movie_id"
        ).fetchall()
    return [dict(row) for row in rows]


# 2. Get one movie
@app.get("/movies/{movie_id}", response_model=Movie)
def get_movie(movie_id: MovieId):
    with get_db() as conn:
        row = conn.execute(
            "SELECT * FROM movies WHERE movie_id = ?", (movie_id,)
        ).fetchone()
    if row is None:
        raise not_found(movie_id)
    return dict(row)


# 3. Add a movie
@app.post("/create_movies", response_model=Movie, status_code=201)
def create_movie(movie: MovieCreate):
    try:
        with get_db() as conn:
            conn.execute(
                """
                INSERT INTO movies (movie_id, title, director, genre, duration, rating)
                VALUES (:movie_id, :title, :director, :genre, :duration, :rating)
                """,
                movie.model_dump(),
            )
    except sqlite3.IntegrityError:  # the primary key already exists
        raise HTTPException(
            status_code=400,
            detail=f"Movie with id {movie.movie_id} already exists",
        )
    return movie


# 4. Update a movie
@app.put("/movies/{movie_id}", response_model=Movie)
def update_movie(movie_id: MovieId, movie: MovieUpdate):
    updated = {"movie_id": movie_id, **movie.model_dump()}
    with get_db() as conn:
        cursor = conn.execute(
            """
            UPDATE movies
            SET title = :title, director = :director, genre = :genre,
                duration = :duration, rating = :rating
            WHERE movie_id = :movie_id
            """,
            updated,
        )
    if cursor.rowcount == 0:  # no row was updated
        raise not_found(movie_id)
    return updated


# 5. Delete a movie
@app.delete("/movies/{movie_id}")
def delete_movie(movie_id: MovieId):
    with get_db() as conn:
        cursor = conn.execute("DELETE FROM movies WHERE movie_id = ?", (movie_id,))
    if cursor.rowcount == 0:  # no row was deleted
        raise not_found(movie_id)
    return {"message": f"Movie with id {movie_id} deleted successfully"}
