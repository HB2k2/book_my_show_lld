from abc import ABC, abstractmethod

# class User:
#     def __init__(self,id, name, bookings):
#         self.id = id
#         self.name = name
#         self.bookings = bookings

class City:
    def __init__(self, id, name):
        self.id = id
        self.name = name

    def __repr__(self):
        return f"City(name='{self.name}')"

class Movie:
    def __init__(self,id, name):
        self.name = name
        self.id = id

    def __repr__(self):
        return f"Movie(id={self.id}, name='{self.name}')"

class Theatre:
    def __init__(self,id,name):#,screens, shows):
        self.id  = id
        self.name = name
        # self.screens = []
        # self.shows = shows

    def __repr__(self):
        return f"Theatre(id={self.id}, name='{self.name}')"

class Screen:
    def __init__(self, id, seats):
        self.id = id
        self.seats = seats

class show:
    def __init__(self, id, screen, movie, starttime):
        self.id = id
        self.screen = screen
        self.movie = movie
        self.starttime = starttime