# Class is a blueprint/idea whereas object is an instance or something built from the idea/blueprint
class Building():
    #below 2 lines are not mandatory but just used for hinting
    no_of_floors: int
    color: str
    def __init__(self,no_of_floors, color):
        self.no_of_floors = no_of_floors
        self.colour = color

#Object1
mybuilding_1 = Building(5,"Grey")

#Object2
mybuilding_2 = Building(10, "Butterscotch")

print(mybuilding_1, mybuilding_2)