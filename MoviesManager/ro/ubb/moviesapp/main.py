from ro.ubb.moviesapp.UI.console import run_console
from ro.ubb.moviesapp.movie.domain.test_Movie_entity import test_all_movie_entity
from ro.ubb.moviesapp.movie.repository.test_repo_movie import test_all_movies_repo
from ro.ubb.moviesapp.movie.service.test_movie_service import test_all_movie_service


def main():
    run_console()
    test_all_movies_repo()
    test_all_movie_entity()
    test_all_movie_service()

main()
