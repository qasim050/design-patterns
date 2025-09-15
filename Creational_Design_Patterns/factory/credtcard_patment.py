from .payment import Payment
class CreditCardPayment(Payment):
    def pay(self,amount:str):
        print(f"the payment of {amount} succesfull using CreditCard payment")