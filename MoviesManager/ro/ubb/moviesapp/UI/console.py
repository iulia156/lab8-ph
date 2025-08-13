from ro.ubb.moviesapp.client.domain.Client import Client
from ro.ubb.moviesapp.client.repository.repo_client import ClientRepository
from ro.ubb.moviesapp.client.service.client_service import ClientService
from ro.ubb.moviesapp.movie.domain.Movie import Movie
from ro.ubb.moviesapp.movie.repository.repo_movie import MovieRepository
from ro.ubb.moviesapp.movie.service.movie_service import MovieService


class ClientManager:
    def __init__(self, service):
        self._service = service

    def add_client(self):
        try:
            client_id = int(input("Introdu ID-ul clientului: ").strip())

            name = input("Introdu numele clientului: ").strip()

            if any(char.isdigit() for char in name):
                print("Eroare: Numele clientului nu poate conține cifre!")
                return

            age = input("Introdu vârsta clientului: ").strip()

            try:
                age = int(age)
                if age <= 0:
                    print("Eroare: Vârsta trebuie să fie un număr pozitiv!")
                    return
            except ValueError:
                print("Eroare: Vârsta trebuie să fie un număr întreg!")
                return

            client = Client(client_id, name, age)
            self._service.add(client)
            print(f"Clientul {name} a fost adăugat cu succes!")
        except ValueError as e:
            print(f"Eroare la adăugarea clientului: {e}")

    def show_client_list(self):
        try:
            clients = self._service.get_all()
            if not clients:
                print("Lista de clienți este goală.")
            else:
                print("Lista de clienți:")
                for client in clients:
                    print(client)
        except ValueError as e:
            print(f"Eroare la afișarea listei: {e}")

    def delete_client(self):
        try:
            if self._service.get_client_count() == 0:
                print("Lista este goala.")
                return

            client_id = int(input("Introdu ID-ul clientului de șters: ").strip())

            self._service.delete(client_id)
            print(f"Clientul cu ID-ul {client_id} a fost șters.")
        except ValueError as e:
            print(f"Eroare la ștergerea clientului: {e}")

    def update_client(self):
        try:
            if self._service.get_client_count() == 0:
                print("Lista este goala.")
                return

            client_id = int(input("Introdu ID-ul clientului de actualizat: ").strip())

            new_name = input(f"Introdu noul nume: ").strip()
            new_age = input(f"Introdu noua vârstă: ").strip()

            newClient=Client(client_id, new_name, int(new_age))

            self._service.update(newClient)
            print(f"Clientul cu ID-ul {client_id} a fost actualizat.")
        except ValueError as e:
            print(f"Eroare la actualizarea clientului: {e}")

    def find_client_by_id(self):
        try:
            client_id = int(input("Introdu ID-ul clientului căutat: ").strip())
            if not client_id:
                print("ID-ul clientului nu poate fi gol.")
                return

            client = self._service.find_by_id(client_id)
            if client:
                print(f"Client găsit: {client}")
            else:
                print(f"Nu există niciun client cu ID-ul {client_id}.")
        except ValueError as e:
            print(f"Eroare la căutarea clientului: {e}")

    def gestionare_clienti(self):
        options = {
            1: self.show_client_list,
            2: self.add_client,
            3: self.delete_client,
            4: self.update_client,
            5: self.find_client_by_id,
            6: self.compare_client_by_age
        }
        while True:
            self.print_client_menu()
            try:
                option = input("Alege o opțiune: ")
                if option.upper() == "X":
                    break
                option = int(option)
                if option in options:
                    options[option]()
                else:
                    print("Opțiunea nu este implementată.")
            except ValueError:
                print("Te rog să introduci un număr valid.")

    def compare_client_by_age(self):
        try:
            client_id1 = int(input("Introduceti id-ul primului client: ").strip())
            client_id2 = int(input("Introduceti id-ul celui de-al doilea client: ").strip())
            result = self._service.compare_clients_by_age(client_id1, client_id2)
            print(result)
        except ValueError as e:
            print(f"Eroare la cautarea filmului: {e}")

    @staticmethod
    def print_client_menu():
        print("\n--- Meniu Clienți ---")
        print("1. Afișează lista de clienți")
        print("2. Adaugă client")
        print("3. Șterge client")
        print("4. Modifica client")
        print("5. Afisare client dupa id")
        print("6. Comparati clienti dupa varsta")
        print("X. Înapoi la meniul principal")

class MovieManager:
    def __init__(self, service):
        self._service = service

    def add_movie(self):
        try:
            movie_id = int(input("Introdu ID-ul filmului: ").strip())

            title = input("Introdu titlul filmului: ").strip()

            if any(char.isdigit() for char in title):
                print("Eroare: Titlul filmului nu poate conține cifre!")
                return

            genre = input("Introdu genul filmului: ").strip()

            if any(char.isdigit() for char in genre):
                print("Eroare: Genul filmului nu poate conține cifre!")
                return

            description = input("Introdu descrierea filmului: ").strip()

            movie = Movie(movie_id, title, description, genre)
            self._service.save(movie)
            print(f"Filmului {title} a fost adăugat cu succes!")
        except ValueError as e:
            print(f"Eroare la adăugarea filmului: {e}")

    def show_movie_list(self):
        try:
            movies = self._service.find_all()
            if not movies:
                print("Lista de filme este goală.")
            else:
                print("Lista de filme:")
                for movie in movies:
                    print(movie)
        except ValueError as e:
            print(f"Eroare la afișarea listei de filme: {e}")

    def delete_movie(self):
        try:
            if self._service.get_movie_count() == 0:
                print("Lista este goală.")
                return

            movie_id = int(input("Introdu ID-ul filmului de șters: ").strip())

            self._service.delete(movie_id)
            print(f"Filmul cu ID-ul {movie_id} a fost șters.")
        except ValueError as e:
            print(f"Eroare la ștergerea filmului: {e}")

    def update_movie(self):
        try:
            if self._service.get_movie_count() == 0:
                print("Lista este goală.")
                return

            movie_id = int(input("Introdu ID-ul filmului de actualizat: ").strip())

            new_title = input("Introdu noul titlu: ").strip()
            new_genre = input("Introdu noul gen: ").strip()
            new_description = input("Introdu noua descriere: ").strip()

            new_movie = Movie(movie_id, new_title, new_description, new_genre)

            self._service.update(new_movie)
            print(f"Filmul cu ID-ul {movie_id} a fost actualizat.")
        except ValueError as e:
            print(f"Eroare la actualizarea filmului: {e}")

    def find_movie_by_id(self):
        try:
            movie_id = int(input("Introdu ID-ul filmului căutat: ").strip())
            if not movie_id:
                print("Nu ati introdus un ID.")
                return

            movie = self._service.find_by_id(movie_id)
            if movie:
                print(f"Film găsit: {movie}")
            else:
                print(f"Nu există niciun film cu ID-ul {movie_id}.")
        except ValueError as e:
            print(f"Eroare la căutarea filmului: {e}")

    def find_movies_by_title(self):
        try:
            title = input("Introduceti titlul: ").strip()
            if not title:
                print("Nu ati introdus un titlu.")
                return
            movies = self._service.find_movies_by_title(title)
            if len(movies) == 0:
                print(f"Nu exista filme cu titlul '{title}'.")
            else:
                print(f"Filme cu titlul '{title}':")
                for movie in movies:
                    print(f"ID: {movie.get_movie_id()} - Titlu: {movie.get_title()} - "
                          f"Descriere: {movie.get_description()} - Gen: {movie.get_genre()}")
        except Exception as e:
            print(f"Eroare la cautarea filmului: {e}")


    def compare_movies_by_genre(self):
        try:
            movie_id1 = int(input("Introdu primul ID: ").strip())
            movie_id2 = int(input("Introdu al doilea ID: ").strip())
            result = self._service.compare_movies_by_genre(movie_id1, movie_id2)
            print(result)
        except ValueError as e:
            print(f"Eroare la cautarea filmului: {e}")

    def compare_movies_by_title(self):
        try:
            movie_id1 = int(input("Introdu primul ID: ").strip())
            movie_id2 = int(input("Introdu al doilea ID: ").strip())
            result = self._service.compare_movies_by_title(movie_id1, movie_id2)
            print(result)
        except ValueError as e:
            print(f"Error: {e}")

    def gestionare_filme(self):
        options = {
            1: self.show_movie_list,
            2: self.add_movie,
            3: self.delete_movie,
            4: self.update_movie,
            5: self.find_movie_by_id,
            6: self.find_movies_by_title,
            7: self.compare_movies_by_genre,
            8: self.compare_movies_by_title
        }
        while True:
            self.print_movie_menu()
            try:
                option = input("Alege o opțiune: ")
                if option.upper() == "X":
                    break
                option = int(option)
                if option in options:
                    options[option]()
                else:
                    print("Opțiunea nu este implementată.")
            except ValueError:
                print("Te rog să introduci un număr valid.")

    @staticmethod
    def print_movie_menu():
        print("\n--- Meniu Filme ---")
        print("1. Afișează lista de filme")
        print("2. Adaugă film")
        print("3. Șterge film")
        print("4. Modifică film")
        print("5. Afișează film după ID")
        print("6. Afiseaza filme cu acealsi titlu")
        print("7. Compara filme dupa gen")
        print("8. Compara filme dupa titlu")
        print("X. Înapoi la meniul principal")

def run_console():
    repository = ClientRepository()
    service = ClientService(repository)
    client_manager = ClientManager(service)
    movie_repository = MovieRepository()
    movie_service = MovieService(movie_repository)
    movie_manager = MovieManager(movie_service)


    while True:
        print("\n--- Meniu Principal ---")
        print("1. Gestionare clienți")
        print("2. Gestionare filme")
        print("X. Ieșire")
        option = input("Alege o opțiune: ").strip().upper()

        if option == "X":
            print("La revedere!")
            break
        elif option == "1":
            client_manager.gestionare_clienti()
        elif option == "2":
            movie_manager.gestionare_filme()
        else:
            print("Opțiunea nu este validă. Te rog să încerci din nou.")
