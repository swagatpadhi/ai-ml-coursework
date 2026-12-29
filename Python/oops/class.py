# class Car:
#     #attribute
#     tyres = 4

#     #method
#     def accelerate(self):
#         print("car accelerates!")

# print(Car().tyres)
# Car().accelerate()

# carObj = Car()


class Bag:
    company = "ABC"

    def __init__(self, material, zips, pockets):
        self.material = material
        self.zips = zips
        self.pockets = pockets

    def show(self):
        print(f"object's details are {self.material}, {self.zips}, {self.pockets}")

nikeBag = Bag("nylon", "2", "2")
dailyObjects = Bag("cotton", "3", "4")

print(nikeBag.company)
nikeBag.show()

#accessing instance attributes through object
print(nikeBag.material)
print(nikeBag.zips)
print(nikeBag.pockets)
nikeBag.pockets = "0"
print("after change:")
nikeBag.show()
print(nikeBag.pockets)

#here show() method belongs to the class, not to the objects.

#material, zips and pockets are instance attributes of each object

# if something(class attribute/ method) belongs to the class, 
# it is shared between each object, and we can access the class attribute/ method(inside the class) via objects (to be more correct, through the variable name that refers to the object in the RAM)

#  Method	        self refers to
# __init__	    the new empty object, the object gets filled by instance attributes, but self still refers to the same object.

#  show	        the object that called show()



# object.method() is effectively/internally:
# ClassName.method(object)



# Bag("jute", "1", "0") creates an empty object
# and runs __init__, which fills it with instance attributes, 
# and later we can make a variable refer that object(with all the
# instance attributes)



# Bag("jute", "1", "0").show() 
# is effectively i.e internally it is Bag.show(Bag("jute", "1", "0"))
# and what gets passed to the self(inside show()) is the object created by Bag("jute", "1", "0") after __init__ has filled it with instance attributes.

# nikeBag.show()       
# internally above line is Bag.show(nikeBag) 

# here the object(which is referred by nikeBag variable) gets passed to self(inside show())




# class Car:
#     #attribute
#     tyres = 4

#     #method
#     def accelerate(self):
#         print("car accelerates!")

# print(Car().tyres)
# Car().accelerate()

# here we have written
# Car().accelerate()
# and Car().accelerate() is internally Car.accelerate(Car())
# so self inside the accelerate() gets the object created by Car().

# and there is no __init__ method, and hence there are no instance attributes in the Car() object.tyres is a class attribute, which the object can still access.

# "no __init__" doesn't always mean "no instance attributes". You can still add them later:
# python

# car.color = "red"
# print(car.__dict__)    # {'color': 'red'}

# here car.color = "red" 
# creates an instance attribute inside the object? Yes