class Movie:
    def __init__(self, movie_id, title, description, genre):
        self.__movie_id = movie_id
        self.__title = title
        self.__description = description
        self.__genre = genre

    def set_movie_id(self, movie_id):
        self.__movie_id = movie_id

    def set_title(self, title):
        self.__title = title

    def set_description(self, description):
        self.__description = description

    def set_genre(self, genre):
        self.__genre = genre

    def get_movie_id(self):
        return self.__movie_id

    def get_title(self):
        return self.__title

    def get_description(self):
        return self.__description

    def get_genre(self):
        return self.__genre

    def __eq__(self, other):
        return self.__title == other.__title

    def __ne__(self, other):
        return self.__genre != other.__genre

    def __lt__(self, other):
        return self.__title < other.__title

    def __gt__(self, other):
        return self.__title > other.__title

    def __str__(self):
        return f"Movie ID: {self.__movie_id}, Title: {self.__title}, Description: {self.__description}, Genre: {self.__genre}"

