from entities import City, Movie, Theatre
from controllers import CityMovieController, MovieTheatreController

if __name__ == "__main__":

    city1 = City(1, "Hyderabad")
    city2 = City(2, "Mumbai")

    # create some movies
    m1 = Movie(101, "KGF")
    m2 = Movie(102, "Pushpa")
    m3 = Movie(103, "BB")

    # create some theaters
    th1 = Theatre(1, "sandhya")
    th2 = Theatre(2, "PVR")
    th3 = Theatre(3, "AMB")

    # controller
    cityMovieController = CityMovieController()
    movieTheatreController = MovieTheatreController()

    # add movies
    cityMovieController.add_movie_to_city(city1, m1)
    cityMovieController.add_movie_to_city(city1, m2)
    cityMovieController.add_movie_to_city(city2, m3)

    # add theatres
    movieTheatreController.add_theatre_to_movie(m2, th1)
    movieTheatreController.add_theatre_to_movie(m1, th2)
    movieTheatreController.add_theatre_to_movie(m3, th3)


    # city_name = input("enter city:")

    # print(f"Movies in {city_name}:", cityMovieController.get_movies_by_city(city1))

    # query
    print("Movies in Hyderabad:", cityMovieController.get_movies_by_city(city1))
    print("Movies in Mumbai:", cityMovieController.get_movies_by_city(city2))
    print("All Movies:", cityMovieController.get_all_movies())

    print("theatre of kgf:", movieTheatreController.get_theatre_by_movie(m1))
    print("theatre of Puspa:", movieTheatreController.get_theatre_by_movie(m2))
    print("theatre of BB:", movieTheatreController.get_theatre_by_movie(m3))
    print("All Theatre:", movieTheatreController.get_all_theatres())
