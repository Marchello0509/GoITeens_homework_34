from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

movies = [
    {
        "id": 1,
        "title": "Inception",
        "director": "Christopher Nolan",
        "release_year": 2010,
        "rating": 8.8
    },
    {
        "id": 2,
        "title": "The Matrix",
        "director": "Lana Wachowski, Lilly Wachowski",
        "release_year": 1999,
        "rating": 8.7
    },
    {
        "id": 3,
        "title": "Interstellar",
        "director": "Christopher Nolan",
        "release_year": 2014,
        "rating": 8.6
    }
]

class Movie(BaseModel):
    id: int = Field(description="Movie id", example=1)
    title: str = Field(description="Movie title", min_length=1, max_length=100, example="Inception")
    director: str = Field(description="Movie director", example="Christopher Nolan")
    release_year: int = Field(description="Year of release", gt=1888, le=2100, example=2010)
    rating: float = Field(description="Movie rating", gt=0, le=10, example=8.8)

@app.get('/movies')
def get_movies():
    return movies

@app.post('/movies/')
async def create_movie(movie: Movie):
    return {
        'message': 'Add new movie',
        'movie': movie
    }

@app.get('/movies/{movie_id}')
def get_movie_id(movie_id: int):
    for movie in movies:
        if movie['id'] == movie_id:
            return movie
    raise HTTPException(status_code=404, detail="Movie not found")

@app.delete('/movies/{movie_id}')
def delete_movie(movie_id: int):
    for index, movie in enumerate(movies):
        if movie['id'] == movie_id:
            deleted_movie = movies.pop(index)  
            return {'detail': f'Movie \'{deleted_movie['title']}\' deleted successfully'}
    
    raise HTTPException(status_code=404, detail="Movie not found")