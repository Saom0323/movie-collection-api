from typing import Literal

from pydantic import BaseModel, Field

# SQLite cannot store an integer bigger than this
MAX_INT = 2**63 - 1


class MovieUpdate(BaseModel):
    """Body for PUT. movie_id comes from the path, so it is not here."""

    title: str = Field(min_length=1)
    director: str = Field(min_length=1)
    genre: Literal["action", "comedy", "drama", "thriller"]
    duration: int = Field(gt=0, le=MAX_INT, description="Runtime in minutes")
    rating: float = Field(ge=0, le=5)


class MovieCreate(MovieUpdate):
    """Body for POST. Same fields as MovieUpdate, plus movie_id."""

    movie_id: int = Field(ge=-MAX_INT, le=MAX_INT)


class Movie(BaseModel):
    """The movie object returned to the client."""

    movie_id: int
    title: str
    director: str
    genre: str
    duration: int
    rating: float
