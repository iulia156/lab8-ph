
class ClientRepository:
    def __init__(self):
        self._clients={}

    def add(self,client):
        if client.get_id() in self._clients:
            raise ValueError("Client already exists")
        self._clients[client.get_id()]=client

    def delete(self,id):
        if id not in self._clients:
            raise ValueError("Client does not exist")
        del self._clients[id]

    def update(self,client):
        if client.get_id() not in self._clients:
            raise ValueError("Client does not exist")
        self._clients[client.get_id()]=client

    def get_all(self):
        clients=[]
        for id in self._clients:
            clients.append(self._clients[id])
        return clients

    def find_by_id(self,id):
        if id not in self._clients:
            raise ValueError("Client does not exist")
        return self._clients[id]

    def get_count(self):
        return len(self._clients)

    def compare_clients_age(self, client1_id, client2_id):
        client1 = self.find_by_id(client1_id)
        client2 = self.find_by_id(client2_id)

        if not client1 or not client2:
            raise ValueError("One or both clients not found.")

        return client1 >= client2

    def add_clients_ages(self, client1_id, client2_id):
        client1 = self.find_by_id(client1_id)
        client2 = self.find_by_id(client2_id)

        if not client1 or not client2:
            raise ValueError("One or both clients not found.")

        return client1 + client2

    def increment_client_age(self, client_id, value):
        client = self.find_by_id(client_id)

        if not client:
            raise ValueError("Client not found.")

        client += value
        return client