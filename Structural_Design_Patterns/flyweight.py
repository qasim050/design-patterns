class Car():
    def __init__(self,type,color,speed):
        self.type = type
        self.speed= speed 
        self.color = color
    def car_info(self):
        print(f"the type is {self.type} the color is {self.color} and the speed is {self.speed}")

class Car_Factory():
    _car = {}
    _count = 0
    @staticmethod
    def Create_car(type,color,speed):
        if (type,color,speed) not in Car_Factory._car:
            car = Car(type,color,speed)
            Car_Factory._car[(type,color,speed)] = car
            Car_Factory._count +=1
        return Car_Factory._car[(type,color,speed)]

car =[
 Car_Factory.Create_car("toyota","red",20),
 Car_Factory.Create_car("toyota","blue",30),
 Car_Factory.Create_car("toyota","red",20),
 Car_Factory.Create_car("toyota","green",10),
Car_Factory.Create_car("toyota","green",10),
]

for cars in car:

    cars.car_info()
    
print(f"Total unique cars created: {Car_Factory._count}")