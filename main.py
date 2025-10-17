# object = A "bundle" of related attributes (variables) and methods (functions)
#          Ex. phone, cup, book
#          You need a "class" to create many objects

# class = (blueprint) used to design the structure and layout of an object
from car import Car

car1 = Car("Camry", 2000, "silver", False)
car2 = Car("Ultima", 2017, "silver", True)

car1.describe()

