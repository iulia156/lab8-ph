class MovieRepository:
    def __init__(self):
        self.__movies = {}

    def save(self, movie):
        if movie.get_movie_id() in self.__movies:
            raise ValueError("Movie already exists")
        self.__movies[movie.get_movie_id()] = movie

    def delete(self, movie_id):
        if movie_id not in self.__movies:
            raise ValueError("Movie does not exist")
        del self.__movies[movie_id]

    def update(self, movie):
        if movie.get_movie_id() not in self.__movies:
            raise ValueError("Movie does not exist")
        self.__movies[movie.get_movie_id()] = movie

    def find_all(self):
        return list(self.__movies.values())

    def find_by_id(self, movie_id):
        if movie_id not in self.__movies:
            raise ValueError("Movie does not exist")
        return self.__movies[movie_id]

    def get_count(self):
        return len(self.__movies)

