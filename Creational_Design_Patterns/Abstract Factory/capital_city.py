from abc import ABC,abstractmethod
class Capital_city(ABC):
    @abstractmethod
    def get_populations(self):
        pass
    @abstractmethod
    def attractive(self):
        pass