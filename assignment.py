# smartphone_oop.py

# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def info(self):
        return f"{self.brand} {self.model}"


# Child class (inherits Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)   # call parent constructor
        self.storage = storage
        self.__battery = battery        # encapsulated (private attribute)

    def charge(self, amount):
        self.__battery = min(100, self.__battery + amount)
        print(f" Battery charged to {self.__battery}%")

    def use(self, hours):
        drain = hours * 10
        if self.__battery > drain:
            self.__battery -= drain
            print(f" Used for {hours}h. Battery left: {self.__battery}%")
        else:
            print(" Not enough battery!")

    def get_battery(self):
        return self.__battery  # controlled access


# Test the class
phone1 = Smartphone("Samsung", "Galaxy S23", "256GB", 80)
print(phone1.info())         # Samsung Galaxy S23
phone1.use(3)                # Uses 30% battery
phone1.charge(20)            # Charges battery
print("Battery check:", phone1.get_battery())
