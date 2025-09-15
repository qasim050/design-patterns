class singleton():
    _instens = None
    def __init__(self):
        raise RuntimeError("this is singleton class")
    @classmethod
    def loggaer(cls,name):
        if cls._instens == None:
            cls._instens = cls.__new__(cls,name)
        return cls._instens
    def __new__(cls, name):
        cls.Name = name
        return cls.Name




class singeltonprime():
    _instens = None
    _count = 0
    def __new__(cls,name):
        if cls._instens == None:
            cls.name = name
            cls._instens = super(singeltonprime,cls).__new__(cls)
            cls._count +=1
        return cls._instens
    @classmethod
    def user_numper(cls):
        return cls._count
    @staticmethod
    def hello():
        print("hello from staticmethod")