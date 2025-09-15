class massege():
    def __init__(self):
        self._From = ""
        self._to = []
        self._body = ""
        self._subject = ""

    def setfrom(self,fro:str):
        self._From = fro
    def setbody(self,body:str):
        self._body = body
    def setsubject(self,sup:str):
        self._subject = sup
    def getto(self):
        return self._to
    def setto(self,to):
        self._to = to
    def send(self):
        print("email have been send")
        print(f"email from {self._From}")
        print(f"email have been send to {self._to}")
        print(f"email have been send subject {self._subject}")
        print(f"email have been send body {self._body}")

class builder():
    def __init__(self):
        self._masseg = massege()
    def addfrom(self,From:str):
        self._masseg.setfrom(From)
        return self
    def addtoo(self,to):
        self._masseg.getto().append(to)
        return self
    def addbody(self,body:str):
        self._masseg.setbody(body)
        
    def addsup(self,sub:str):
        self._masseg.setsubject(sub)
        return self
    def build(self):
        return self._masseg
m = (builder()
     .addfrom("gasim")
     .addtoo("ali")
     .addbody("you are my frind man")
     .addsup("frind")
     .build()
     )
m.send()