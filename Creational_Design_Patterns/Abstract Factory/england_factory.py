from international_factory import InterntionalFactory
from english import Englash
from london import London
class EnglandFactory(InterntionalFactory):
    def get_language(self):
        return Englash()
    def get_capital_city(self):
        return London()