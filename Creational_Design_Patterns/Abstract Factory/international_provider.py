from egypt_factory import EgyptFactory
from england_factory import EnglandFactory
from contry import Contry
class InternatonalProvider():
    @staticmethod
    def create(contry:Contry):
        if contry == contry.egiypt:
            return EgyptFactory()
        if contry ==Contry.england:
            return EnglandFactory()
        else:
            raise ValueError("not supported")
        