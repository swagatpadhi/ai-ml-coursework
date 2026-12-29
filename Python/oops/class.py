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