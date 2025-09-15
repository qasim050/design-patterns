from abc import ABC , abstractmethod

class Coponent(ABC):
    @abstractmethod
    def size(self):
        pass

class file(Coponent):
    def __init__(self,size):
        self._size = size
    def size(self):
        return self._size
    
class folder(Coponent):
    def __init__(self,coponent):

        self._component = coponent
    def size(self):
        sum = 0
        for comp in self._component:
            sum += comp.size()
        return sum
    def add(self,comp):
        self._component.append(comp)
    
python_print = file(124)
python_return = file(200)
python_def = file(55)

learn_python = folder([python_def,python_print,python_return])

cs_consle_write_line = file(300)
cs_return = file(30)
learn_cs = folder([cs_consle_write_line,cs_return])

print(python_def.size())
print(learn_python.size())
print(learn_cs.size())

dasktop = folder([learn_cs,learn_python])
print(dasktop.size())
python_add =file(1000)
learn_python.add(python_add)
print(learn_python.size())