class MovieService:
    def __init__(self, movie_repository):
        self._movie_repository = movie_repository

    def save(self, movie):
        try:
            self._movie_repository.save(movie)
        except ValueError as e:
            raise ValueError(f"Cannot add movie: {e}")

    def delete(self, movie_id):
        try:
            self._movie_repository.delete(movie_id)
        except ValueError as e:
            raise ValueError(f"Cannot delete movie: {e}")

    def update(self, movie):
        try:
            self._movie_repository.update(movie)
        except ValueError as e:
            raise ValueError(f"Cannot update movie: {e}")

    def find_all(self):
        return self._movie_repository.find_all()

    def find_by_id(self, movie_id):
        try:
            return self._movie_repository.find_by_id(movie_id)
        except ValueError as e:
            raise ValueError(f"Cannot find movie: {e}")

    def get_movie_count(self):
        return self._movie_repository.get_count()

    def find_movies_by_title(self, title):
        movies = self._movie_repository.find_all()
        matching_movies = []
        for movie in movies:
            if movie.get_title() == title:
                matching_movies.append(movie)
            return matching_movies

    def compare_movies_by_genre(self, movie_id1, movie_id2):
        try:
            movie1 = self._movie_repository.find_by_id(movie_id1)
            movie2 = self._movie_repository.find_by_id(movie_id2)
            if movie1 != movie2:
                return f"Filmele '{movie1.get_title()}' si '{movie2.get_title()}' au genuri diferite."
            else:
                return f"Filmele '{movie1.get_title()}' si '{movie2.get_title()}' au acelasi gen."
        except ValueError as e:
            raise ValueError(f"ID-uri invalide")

    def compare_movies_by_title(self, movie_id1, movie_id2):
        try:
            movie1 = self._movie_repository.find_by_id(movie_id1)
            movie2 = self._movie_repository.find_by_id(movie_id2)
            if movie1 < movie2:
                return f"'{movie1.get_title()}' este alfabetic inaintea '{movie2.get_title()}'."
            elif movie1 > movie2:
                return f"'{movie1.get_title()}' este alfabetic dupa '{movie2.get_title()}'."
            else:
                return f"'filmele {movie1.get_title()}' si '{movie2.get_title()} sunt identice'."
        except ValueError as e:
            raise ValueError(f"Error comparing movies: {e}")


