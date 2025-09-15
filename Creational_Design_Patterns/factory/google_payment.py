from .payment import Payment
class GooglePayment(Payment):
    def pay(self,amount:str):
        print(f"the payment of {amount} succesfull using google payment")