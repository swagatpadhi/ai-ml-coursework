
# # super class
# class Animal: 
#     legs = "Legs of animal"

#     def makeSound(self):
#         print("Sound of animal")

# # sub class
# class Cat(Animal):
#     pass

# kitten = Cat()
# print(kitten.legs)
# kitten.makeSound()


# class Animal:
#     def __init__(self, name):
#         self.name = name

# class Dog(Animal):
#     def __init__(self, name, breed):
#         super().__init__(name)
#         self.breed = breed

# p = Dog("Tommy", "Poodle")
# print(p.__dict__)


# Multiple Inheritance

# class Animal:
#     def __init__(self, name):
#         pass

# class Human:
#     def __init__(self, name, age):
#         pass

# class Robot(Human, Animal):
#     name3 = "robo"

# r = Robot()


#Multilevel Inheritance

class Factory:
    def __init__(self, material, z):
        self.material = material
        self.zips = z

class BhopalFactory(Factory):
    def __init__(self, material, zips, color):
        super().__init__(material, zips)
        self.color = color

class PuneFactory(BhopalFactory):
    def __init__(self, material, zips, color, pockets):
        super().__init__(material, zips, color)
        self.pockets = pockets

bg = PuneFactory("Cotton", 2, "Black", 4)
print(bg.__dict__)

# The calls go upward (Pune → Bhopal → Factory), but the attributes are set top-down as the calls return.
# There is only one object, and all three __init__ methods add to it.