from ro.ubb.moviesapp.movie.domain.Movie import Movie
from ro.ubb.moviesapp.movie.repository.repo_movie import MovieRepository


def setup():
    movie_repo = MovieRepository()
    movie_repo.save(Movie(1, 'titanic', 'frumos', 'drama'))
    movie_repo.save(Movie(2, 'gladiator', 'exceptional', 'actiune'))
    return movie_repo


def test_save():
    movie_repo = setup()
    assert (len(movie_repo.find_all()) == 2)
    assert (movie_repo.find_by_id(1).get_movie_id() == 1)
    try:
        movie_repo.save(Movie(2, 'anora', 'genial', 'romance'))
        assert (False)
    except ValueError:
        assert (True)

def test_delete():
    movie_repo = setup()
    assert (len(movie_repo.find_all()) == 2)
    movie_repo.delete(1)
    assert (len(movie_repo.find_all()) == 1)
    assert movie_repo.find_by_id(1) is None

def test_update():
    movie_repo = setup()
    assert (len(movie_repo.find_all()) == 2)
    updated_movie = Movie(1, 'titanic', 'extraordinar', 'drama')
    movie_repo.update(updated_movie)
    assert (movie_repo.find_by_id(1).get_description() == 'extraordinar')
    assert (movie_repo.find_by_id(1).get_title() == 'titanic')
    assert (movie_repo.find_by_id(1).get_genre() == 'drama')

def test_find_by_id():
    movie_repo = setup()
    assert (len(movie_repo.find_all()) == 2)
    assert (movie_repo.find_by_id(1).get_id() == 1)
    movie = movie_repo.find_by_id(1)
    assert movie.get_title() == 'titanic'
    assert movie.get_description() == 'frumos'
    assert movie.get_genre() == 'drama'
    assert movie_repo.find_by_id(6) is None

def test_find_all():
    movie_repo = setup()
    assert (len(movie_repo.find_all()) == 2)
    assert (isinstance(movie_repo.find_all(), list))

def test_all_movies_repo():
    test_save()
    test_find_all()
    test_delete()
    test_update()
    test_find_by_id()
