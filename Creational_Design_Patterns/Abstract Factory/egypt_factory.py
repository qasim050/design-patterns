from international_factory import InterntionalFactory
from arbic import Arbic
from cairo import Cairo
class EgyptFactory(InterntionalFactory):
    def get_language(self):
        return Arbic()
    
    def get_capital_city(self):
        return Cairo()
    