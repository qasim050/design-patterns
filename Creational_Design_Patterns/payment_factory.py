from inspect import getmembers, isclass, isabstract
import factory

class PaymentFactory(object):
    implemented_factory = {}

    def __init__(self):
        self.load_payment_methods()

    def load_payment_methods(self):
        members = getmembers(factory, lambda m:isclass(m) and not isabstract(m))
        for name,_type in members:
            if isclass(_type) and issubclass(_type,factory.payment.Payment):
                self.implemented_factory[name] = _type
    
    def create(self,payment_type:str):
        if payment_type in self.implemented_factory:
            return self.implemented_factory[payment_type]()
        else:
            raise ValueError(f"the {payment_type} payment is not supported")


factory = PaymentFactory()
payment1= factory.create("GooglePayment")
payment1.pay(100)

payment2= factory.create("PayPalPayment")
payment2.pay(100)

payment3= factory.create("ApplePayment")
payment3.pay(100)