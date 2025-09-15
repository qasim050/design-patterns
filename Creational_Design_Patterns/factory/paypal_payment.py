from .payment import Payment
class PayPalPayment(Payment):
    def pay(self,amount:str):
        print(f"the payment of {amount} succesfull using PayPal payment")