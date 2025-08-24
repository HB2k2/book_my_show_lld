from entities import City, Movie, Theatre

class CityMovieController:
    def __init__(self):
        self.city_movie_map = {}
        self.all_movies = []

    def add_movie_to_city(self, city: City, movie: Movie):
        # store in city mapping
        if city.id not in self.city_movie_map:
            self.city_movie_map[city.id] = {"city": city, "movies": []}
        self.city_movie_map[city.id]["movies"].append(movie)

        # also keep global list (avoid duplicates)
        if movie not in self.all_movies:
            self.all_movies.append(movie)

    def get_movies_by_city(self, city: City):
        return self.city_movie_map.get(city.id, {}).get("movies", [])

    def get_all_movies(self):
        return self.all_movies
    
class MovieTheatreController:
    def __init__(self):
        self.movie_theatre_map = {}
        self.all_theatre = []

    def add_theatre_to_movie(self, movie: Movie, theatre : Theatre):
        if theatre.id not in self.movie_theatre_map:
            self.movie_theatre_map[movie.id] = {"movie":movie, "theatre": []}
        self.movie_theatre_map[movie.id]["theatre"].append(theatre)

        if theatre not in self.all_theatre:
            self.all_theatre.append(theatre)

    def get_theatre_by_movie(self, movie:Movie):
        return self.movie_theatre_map.get(movie.id, {}).get("theatre",[])
    
    def get_all_theatres(self):
        return self.all_theatre
