from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from services.tmdb_service import get_popular_movies
from services.tmdb_service import get_top_rated_movies
from services.tmdb_service import get_popular_series
from services.tmdb_service import get_top_rated_series
from services.tmdb_service import get_movie_videos, get_series_videos
from services.tmdb_service import get_similar_movies, get_similar_series

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Movie API funcionando 🚀"}

@app.get("/movies/popular")
def popular_movies():
    return get_popular_movies()

@app.get("/movies/top-rated")
def top_rated_movies():
    return get_top_rated_movies()

@app.get("/series/popular")
def popular_series():
    return get_popular_series()

@app.get("/series/top-rated")
def top_rated_series():
    return get_top_rated_series()

@app.get("/movie/{movie_id}/videos")
def movie_videos(movie_id: int):
    return get_movie_videos(movie_id)

@app.get("/series/{series_id}/videos")
def series_videos(series_id: int):
    return get_series_videos(series_id)

@app.get("/movie/{movie_id}/similar")
def similar_movies(movie_id: int):
    return get_similar_movies(movie_id)

@app.get("/series/{series_id}/similar")
def similar_series(series_id: int):
    return get_similar_series(series_id)