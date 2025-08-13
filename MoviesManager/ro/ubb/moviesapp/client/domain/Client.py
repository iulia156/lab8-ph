class Client:
    def __init__(self,id,name,age):
        self.__id=id
        self.__name=name
        self.__age=age

    def __str__(self):
        return f"ID: {self.__id}, Name: {self.__name}, Age: {self.__age}"

    def get_id(self):
        return self.__id

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def set_name(self,name):
        self.__name= name

    def set_cnp(self,age):
        self.__age= age

    def __le__(self, other):
        return self.__age <= other.__age

    def __ge__(self, other):
        return self.__age >= other.__age

    def __add__(self, other):
        return self.__age + other.__age

    def __iadd__(self, value):
        self.__age += value
        return self
