
class ClientService:
    def __init__(self, repository):
        self._repository = repository

    def add(self, client):
        try:
            self._repository.add(client)
        except ValueError as e:
            raise ValueError(f"Cannot add client: {e}")

    def delete(self, id):
        try:
            self._repository.delete(id)
        except ValueError as e:
            raise ValueError(f"Cannot delete client: {e}")

    def update(self, client):
        try:
            self._repository.update(client)
        except ValueError as e:
            raise ValueError(f"Cannot update client: {e}")

    def get_all(self):
        return self._repository.get_all()

    def find_by_id(self, id):
        try:
            return self._repository.find_by_id(id)
        except ValueError as e:
            raise ValueError(f"Cannot find client: {e}")

    def get_client_count(self):
        return self._repository.get_count()

    def compare_clients_by_age(self, client1_id, client2_id):
        try:
            client1 = self._repository.find_by_id(client1_id)
            client2 = self._repository.find_by_id(client2_id)

            if self._repository.compare_clients_age(client1_id, client2_id):
                return f"Clientul '{client1.get_name()}' ({client1.get_age()} ani) este mai mare sau egal ca vârstă cu '{client2.get_name()}' ({client2.get_age()} ani)."
            else:
                return f"Clientul '{client1.get_name()}' ({client1.get_age()} ani) este mai mic ca vârstă decât '{client2.get_name()}' ({client2.get_age()} ani)."
        except ValueError as e:
            raise ValueError(f"Error comparing clients: {e}")

    def add_clients_ages(self, client1_id, client2_id):
        try:
            client1 = self._repository.find_by_id(client1_id)
            client2 = self._repository.find_by_id(client2_id)

            total_age = self._repository.add_clients_ages(client1_id, client2_id)
            return f"Vârsta totală a clienților '{client1.get_name()}' și '{client2.get_name()}' este {total_age} ani."
        except ValueError as e:
            raise ValueError(f"Error adding client ages: {e}")

    def increment_client_age(self, client_id, value):
        try:
            client = self._repository.find_by_id(client_id)
            client = self._repository.increment_client_age(client, value)

            return f"Vârsta clientului '{client.get_name()}' a fost incrementată la {client.get_age()} ani."
        except ValueError as e:
            raise ValueError(f"Error incrementing client age: {e}")