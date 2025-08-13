from ro.ubb.moviesapp.movie.domain.Movie import Movie
from ro.ubb.moviesapp.movie.repository.repo_movie import MovieRepository
from ro.ubb.moviesapp.movie.service.movie_service import MovieService


def setup():
    movie_repository = MovieRepository()
    movie_service = MovieService(movie_repository)
    movie_service.save(Movie(1, 'titanic', 'frumos', 'drama'))
    movie_service.save(Movie(2, 'gladiator', 'genial', 'actiune'))
    return movie_service

def test_save():
    movie_service = setup()
    movie_service.save(Movie(3, 'inception', 'superb', 'sci-fi'))
    assert (len(movie_service.find_all()) == 3)
    try:
        movie_service.save(Movie(2, 'duplicat', 'descriere', 'Gen'))
        assert False
    except ValueError as e:
        assert str(e) == "Cannot add movie: Movie ID already exists"


def test_delete():
    movie_service = setup()
    movie_service.delete(1)
    assert (len(movie_service.find_all()) == 1)
    try:
        movie_service.delete(99)
        assert False
    except ValueError as e:
        assert str(e) == "Cannot delete movie: Movie not found"


def test_update():
    movie_service = setup()
    updated_movie = Movie(1, 'titanic updated', 'updated description', 'drama')
    movie_service.update(updated_movie)
    assert (movie_service.find_by_id(1).get_title() == 'titanic updated')
    try:
        movie_service.update(Movie(9, 'nonexistent', 'description', 'genre'))
        assert False
    except ValueError as e:
        assert (str(e) == "Cannot update movie: Movie does not exist")


def test_find_all():
    movie_service = setup()
    movies = movie_service.find_all()
    assert (len(movies) == 2)
    assert (isinstance(movies, list))


def test_find_by_id():
    movie_service = setup()
    movie = movie_service.find_by_id(1)
    assert (movie.get_title() == 'titanic')
    try:
        movie_service.find_by_id(9)
        assert False
    except ValueError as e:
        assert (str(e) == "Cannot find movie: Movie not found")


def test_get_movie_count():
    movie_service = setup()
    assert (movie_service.get_movie_count() == 2)


def test_find_movies_by_title():
    movie_service = setup()
    matching_movies = movie_service.find_movies_by_title('titanic')
    assert len(matching_movies) == 1
    assert matching_movies[0].get_title() == 'titanic'
    matching_movies = movie_service.find_movies_by_title('nonexistent')
    assert len(matching_movies) == 0


def test_compare_movies_by_genre():
    movie_service = setup()
    result = movie_service.compare_movies_by_genre(1, 2)
    assert result == "Filmele 'titanic' si 'gladiator' au genuri diferite."
    movie_service.save(Movie(3, 'new drama', 'description', 'drama'))
    result = movie_service.compare_movies_by_genre(1, 3)
    assert result == "Filmele 'titanic' si 'new drama' au acelasi gen."
    try:
        movie_service.compare_movies_by_genre(1, 99)
        assert False
    except ValueError as e:
        assert str(e) == "ID-uri invalide"


def test_compare_movies_by_title():
    movie_service = setup()
    result = movie_service.compare_movies_by_title(1, 2)
    assert result == "'gladiator' este inaintea 'titanic'."
    movie_service.save(Movie(3, 'titanic', 'frumos', 'drama'))
    result = movie_service.compare_movies_by_title(1, 3)
    assert result == "'filmele titanic si titanic sunt identice'."
    try:
        movie_service.compare_movies_by_title(1, 99)
        assert False
    except ValueError as e:
        assert str(e) == "Error comparing movies: Movie not found"

def test_all_movie_service():
    test_save()
    test_delete()
    test_update()
    test_find_by_id()
    test_find_movies_by_title()
    test_compare_movies_by_title()
    test_compare_movies_by_genre()
    test_find_all()
    test_get_movie_count()

