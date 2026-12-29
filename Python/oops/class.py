class Car:
    #attribute
    tyres = 4

    #method
    def accelerate(self):
        print("car accelerates!")

# print(Car().tyres)
# Car().accelerate()

# carObj = Car()


class BagFactory:
    def __init__(self, material, zips, pockets):
        self.material = material
        self.zips = zips
        self.pockets = pockets

nikeBag = BagFactory("nylon", "2", "2")
dailyObjects = BagFactory("cotton", "3", "4")