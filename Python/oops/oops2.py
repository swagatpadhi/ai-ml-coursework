# class Car:
#     #attribute
#     tyres = 4

#     #method
#     def accelerate(self):
#         print("car accelerates!")

# print(Car().tyres) # object 1
# Car().accelerate() # object 2

# here through objects we are trying to access the class attribute
# and the method, accelerate() inside the class. 

#Total there are 2 objects here. Each of them are empty objects.
#By empty objects, we mean they have no instance attributes.

#Each object here can access tyres and accelerate()

# self(inside accelerate method)points to the object created by Car()
#and
#self(inside the accelerate()) gets the object created by Car()
#both are same thing.


# class Bag:
#     company = "ABC"

#     def __init__(self, material, zips, pockets):
#         self.material = material
#         self.zips = zips
#         self.pockets = pockets

#     def show(self):
#         print(f"object's details are {self.material}, {self.zips}, {self.pockets}")

# nike = Bag("Cotton", 2, 0)
# print(nike.__dict__)


# Instance method
# Works with one particular object.
# First parameter is self, which receives the object automatically
# No decorator needed.
# Call it through an object: s1.show()

# Class method
# Works with the class and its class attributes.
# Marked with @classmethod.
# First parameter is cls, which receives the class automatically.
# Usually called through the class: Student.change_school("XYZ")

# Static method
# A helper(A helper is a small function that does one supporting job) related to the class, which receives neither object nor class automatically.
# Marked with @staticmethod.
# No self or cls. You pass all the values yourself.
# Usually called through the class: Student.is_pass(80)


class Student:
    school = "ABC"                    # class attribute

    def __init__(self, name):           #instance method
        self.name = name              # instance attribute

    def show(self):                   # instance method
        print(self.name, self.school)

    @classmethod
    def change_school(cls, new_name): # class method
        cls.school = new_name

    @staticmethod
    def is_pass(marks):               # static method
        return marks >= 35

s1 = Student("Asha")

s1.show()                      # Asha ABC
Student.change_school("XYZ")
s1.show()                      # Asha XYZ
print(Student.is_pass(80))     # True