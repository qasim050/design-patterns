class Receiving_Order:
    def receiving(self):
        print("the order is resived")
        
class Execute_Order:
    def execute(self):
        print("the order is beening execute")

class Deliver_Order:
    def deliver(self):
        print("the order is beening deliver")
        
class Invoice_Order:
    def Invoice(self):
        print("invoice received and paid")
        
class Buying:
    def __init__(self):
     self.reciving = Receiving_Order()
     self.execute = Execute_Order()
     self.deliver = Deliver_Order()
     self.invoice = Invoice_Order()
    def Buying(self):
     self.reciving.receiving()
     self.execute.execute()
     self.deliver.deliver()
     self.invoice.Invoice()
     
     
buy = Buying()
buy.Buying( )