from england_factory import EnglandFactory
from egypt_factory import EgyptFactory
from international_provider import InternatonalProvider
from contry import Contry
def main():
    factory = EnglandFactory()
    language = factory.get_language()
    CapitalCity = factory.get_capital_city()
    print(f"tha Language is: {language.__class__.__name__}")
    print(language.greet())
    print(f"the capitalcity {CapitalCity.__class__.__name__}")
    print(f"the populatoin is: {CapitalCity.get_populations()}")
    print(f"famos plase is: {CapitalCity.attractive()}")



def main2():
    contry = Contry.england
    factory2 = InternatonalProvider.create(contry)
    language2 = factory2.get_language()
    CapitalCity2 = factory2.get_capital_city()
    print(f"the contry is: {contry.name}")
    print(f"tha Language is: {language2.__class__.__name__}")
    print(language2.greet())
    print(f"the capitalcity {CapitalCity2.__class__.__name__}")
    print(f"the populatoin is: {CapitalCity2.get_populations()}")
    print(f"famos plase is: {CapitalCity2.attractive()}")


if __name__ == '__main__':
    main2()