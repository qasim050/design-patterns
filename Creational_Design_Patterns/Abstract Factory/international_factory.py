from abc import ABC ,abstractmethod
from capital_city import Capital_city
from language import Language
class InterntionalFactory(ABC):
    def get_language(self) -> Language:
        pass
    def get_capital_city(self)-> Capital_city:
        pass

    