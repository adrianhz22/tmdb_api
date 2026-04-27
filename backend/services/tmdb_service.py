import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("TMDB_API_KEY")
BASE_URL = "https://api.themoviedb.org/3"

def get_popular_movies():
    url = f"{BASE_URL}/movie/popular"

    params = {
        "api_key": API_KEY,
        "language": "es-ES",
        "page": 1
    }

    response = requests.get(url, params=params)
    response.raise_for_status()

    data = response.json()

    movies = []
    for movie in data["results"]:
        movies.append({
            "id": movie["id"],
            "title": movie["title"],
            "overview": movie["overview"],
            "poster": movie["poster_path"],
            "backdrop": movie["backdrop_path"],
            "rating": movie["vote_average"]
        })

    return movies

def get_top_rated_movies():
    url = f"{BASE_URL}/movie/top_rated"

    params = {
        "api_key": API_KEY,
        "language": "es-ES",
        "page": 1
    }

    response = requests.get(url, params=params)
    response.raise_for_status()

    data = response.json()

    movies = []
    for movie in data["results"]:
        movies.append({
            "id": movie["id"],
            "title": movie["title"],
            "overview": movie["overview"],
            "poster": movie["poster_path"],
            "backdrop": movie["backdrop_path"],
            "rating": movie["vote_average"]
        })

    return movies

def get_popular_series():
    url = f"{BASE_URL}/tv/popular"

    params = {
        "api_key": API_KEY,
        "language": "es-ES",
        "page": 1
    }

    response = requests.get(url, params=params)
    response.raise_for_status()

    data = response.json()

    series = []
    for serie in data["results"]:
        series.append({
            "id": serie["id"],
            "title": serie["name"],
            "overview": serie["overview"],
            "poster": serie["poster_path"],
            "backdrop": serie["backdrop_path"],
            "rating": serie["vote_average"]
        })

    return series

def get_top_rated_series():
    url = f"{BASE_URL}/tv/top_rated"

    params = {
        "api_key": API_KEY,
        "language": "es-ES",
        "page": 1
    }

    response = requests.get(url, params=params)
    response.raise_for_status()

    data = response.json()

    series = []
    for serie in data["results"]:
        series.append({
            "id": serie["id"],
            "title": serie["name"],
            "overview": serie["overview"],
            "poster": serie["poster_path"],
            "backdrop": serie["backdrop_path"],
            "rating": serie["vote_average"]
        })

    return series

def get_movie_videos(movie_id):
    url = f"{BASE_URL}/movie/{movie_id}/videos"

    params = {
        "api_key": API_KEY,
        "language": "es-ES"
    }

    response = requests.get(url, params=params)
    response.raise_for_status()

    return response.json()

def get_series_videos(series_id):
    url = f"{BASE_URL}/tv/{series_id}/videos"

    params = {
        "api_key": API_KEY,
        "language": "es-ES"
    }

    response = requests.get(url, params=params)
    response.raise_for_status()

    return response.json()

def get_similar_movies(movie_id):
    url = f"{BASE_URL}/movie/{movie_id}/similar"

    params = {
        "api_key": API_KEY,
        "language": "es-ES",
        "page": 1
    }

    response = requests.get(url, params=params)
    response.raise_for_status()

    data = response.json()

    return [
        {
            "id": movie["id"],
            "title": movie["title"],
            "overview": movie["overview"],
            "poster": movie["poster_path"],
            "backdrop": movie["backdrop_path"],
            "rating": movie["vote_average"]
        }
        for movie in data["results"]
    ]

def get_similar_series(series_id):
    url = f"{BASE_URL}/tv/{series_id}/similar"

    params = {
        "api_key": API_KEY,
        "language": "es-ES",
        "page": 1
    }

    response = requests.get(url, params=params)
    response.raise_for_status()

    data = response.json()

    return [
        {
            "id": serie["id"],
            "title": serie["name"],
            "overview": serie["overview"],
            "poster": serie["poster_path"],
            "backdrop": serie["backdrop_path"],
            "rating": serie["vote_average"]
        }
        for serie in data["results"]
    ]