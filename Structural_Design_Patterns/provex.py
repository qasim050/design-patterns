from abc import abstractmethod,ABC

class Iperson(ABC):
    @staticmethod
    def person_method(selef):
        pass

class Person(Iperson):
    def person_method(self):
        print(f"this is {self.__class__.__name__}")


class Proxy(Iperson):

    def __init__(self):
        self.person = Person()
    def person_method(self):
        self.person.person_method()
        print(f"this is {self.__class__.__name__}")

person = Proxy()
person.person_method()



              