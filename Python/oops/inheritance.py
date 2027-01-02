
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

# here why can't we write 
# bg = PuneFactory("Cotton", 2, "Black")

# my question is why do we need to give 4 arguments?

# __init__ gets automatically called when you create an object.
# PuneFactory(....) creates the object and then calls __init__ on it, automatically.
# Only one __init__ is called automatically:PuneFactory.__init__
# The parent versions don't run on their own, which is why you need super().__init__(...)
# # If PuneFactory had no __init__, Python would automatically call BhopalFactory.__init__, and you'd pass three arguments.(this is possible because of inheritance), 
# PuneFactory here (in this imaginary scenario, where it has no __init__) has inherited the BhopalFactory's
# __init__, (note: the __init__ method of BhopalFactory doesn't get copied, just that the class PuneFactory,
# has access to the __init__ of BhopalFactory)



