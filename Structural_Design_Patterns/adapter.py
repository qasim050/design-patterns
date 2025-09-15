from abc import ABC ,abstractmethod

class Iusplugconnector(ABC):
    def Give_Electric(self):
        pass
    
class US_pLug_Connector(Iusplugconnector):
    def Give_Electric(self):
        print("this is US plug connector")
        
class USsocket():
    def Plug_In(self,us_plug):
        us_plug.Give_Electric()
        
        
class Iukplugconnector(ABC):
    def Provide_Electric(self):
        pass
    
class UKsocket():
    def Plug_In(self,uk_plug):
        print("this UK socket")
        uk_plug.Provide_Electric()
class UStoUKplugAdapter(Iukplugconnector):
    def __init__(self,us_plug):
        self.us = us_plug
    def Provide_Electric(self):
        self.us.Give_Electric()

US_Plug = US_pLug_Connector()
uk_socket = UKsocket()
US_Adpter = UStoUKplugAdapter(US_Plug)
uk_socket.Plug_In(US_Adpter)









class IA (ABC):
    @abstractmethod
    def method_A(self):
        pass
class IB(ABC):
    @abstractmethod
    def method_B(self):
        pass
class A(IA):
    def method_A(self):
        print("this is method A")
class B(IB):
    def method_B(self):
        print("this is method B")
        
class Badapter(IA):
    def __init__(self):
        self.classB = B()
    def method_A(self):
        self.classB.method_B()
        
        
personA = A()
personA.method_A()

personB = Badapter()
personB.method_A()