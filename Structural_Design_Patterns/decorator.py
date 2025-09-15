class Sandwich():
    discription = "unknow sandeich"
    def cost(self):
        raise NotImplementedError()
    def get_discription(self):
        return self.discription
class Subwayclub(Sandwich):
    def __init__(self):
        self.discription = "subway samdwich"
    def cost(self):
        return 8.99
class Chess(Sandwich):
    def __init__(self):
        self.discription = "chess samdwich"
    def cost(self):
        return 5.45
class Burger(Sandwich):
    def __init__(self):
        self.discription = "Burger samdwich"
    def cost(self):
        return 10
class SandwichDecorator(Sandwich):
    def __init__(self,sandwich : Sandwich):
        super().__init__() 
        self.sandwich = sandwich
    def get_discription(self):
        return self.sandwich.get_discription()
class Avocado(SandwichDecorator):
    def get_discription(self):
        return self.sandwich.get_discription() + " Avocado"
    def cost(self):
        return self.sandwich.cost() + 5
class Cetchup(SandwichDecorator):
    def get_discription(self):
        return self.sandwich.get_discription() + " Cetchop"
    def cost(self):
        return self.sandwich.cost() + 2.5
    

clup = Subwayclub()
print(f"{clup.get_discription()} - {clup.cost()}")
burger = Burger()
burger = Avocado(burger)
burger = Cetchup(burger)
print(f"{burger.get_discription()} - {burger.cost()}")


# class Sandwich():
#     description = "unknown sandwich"
    
#     def cost(self):
#         raise NotImplementedError()
    
#     def get_description(self):
#         return self.description

# class Subwayclub(Sandwich):
#     def __init__(self):
#         self.description = "subway sandwich"
    
#     def cost(self):
#         return 8.99

# class Cheese(Sandwich):
#     def __init__(self):
#         self.description = "cheese sandwich"
    
#     def cost(self):
#         return 5.45

# class Burger(Sandwich):
#     def __init__(self):
#         self.description = "burger sandwich"
    
#     def cost(self):
#         return 10

# class SandwichDecorator(Sandwich):
#     def __init__(self, sandwich: Sandwich):
#         self.sandwich = sandwich
    
#     def get_description(self):
#         return self.sandwich.get_description()

# class Avocado(SandwichDecorator):
#     def get_description(self):
#         return self.sandwich.get_description() + " with Avocado"
    
#     def cost(self):
#         return self.sandwich.cost() + 5

# class Ketchup(SandwichDecorator):
#     def get_description(self):
#         return self.sandwich.get_description() + " with Ketchup"
    
#     def cost(self):
#         return self.sandwich.cost() + 2.5

# # Testing the classes
# club = Subwayclub()
# print(f"{club.get_description()} - ${club.cost()}")

# burger = Burger()
# burger = Avocado(burger)
# burger = Ketchup(burger)
# print(f"{burger.get_description()} - ${burger.cost()}")
