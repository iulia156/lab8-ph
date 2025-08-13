from ro.ubb.moviesapp.movie.domain.Movie import Movie


def test_create_movie():
    m = Movie(1, 'titanic', 'frumos', 'drama')
    assert (m.get_movie_id() == 1)
    assert (m.get_title() == 'titanic')
    assert (m.get_description() == 'frumos')
    assert (m.get_genre() == 'drama')

def test_get_set():
    m = Movie(1, 'titanic', 'frumos', 'drama' )
    m.set_movie_id(2)
    assert (m.get_movie_id() == 2)
    m.set_title('gladiator')
    assert (m.get_title() == 'gladiator')
    m.set_description('exceptional')
    assert (m.get_description() == 'exceptional')
    m.set_genre('actiune')
    assert (m.get_genre() == 'actiune')

def test___eq__():
    m1= Movie(1, 'titanic', 'frumos', 'drama')
    m2= Movie(2, 'titanic', 'frumos', 'drama')
    assert (m1 == m2)

def test___ne__():
    m1 = Movie(1, 'titanic', 'frumos', 'drama')
    m2 = Movie(2, 'gladiator', 'frumos', 'actiune')
    assert(m1 != m2)

def test___lt__():
    m1 = Movie(2, 'gladiator', 'frumos', 'drama')
    m2 = Movie(1, 'titanic', 'frumos', 'drama')
    assert (m1 < m2)

def test___gt__():
    m1 = Movie(1, 'titanic', 'frumos', 'drama')
    m2 = Movie(2, 'gladiator', 'frumos', 'drama')
    assert (m1 > m2)

def test_all_movie_entity():
    test_create_movie()
    test_get_set()
    test___eq__()
    test___lt__()
    test___gt__()
    test___ne__()
