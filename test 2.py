from abc import ABC, abstractmethod

# Abstract Class
class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

    @abstractmethod
    def fuel_type(self):
        pass


# Child Class 1
class Car(Vehicle):
    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")

    def fuel_type(self):
        print("Petrol")


# Child Class 2
class Bike(Vehicle):
    def start(self):
        print("Bike started")

    def stop(self):
        print("Bike stopped")

    def fuel_type(self):
        print("Petrol")


# Child Class 3
class Tesla(Vehicle):
    def start(self):
        print("Tesla started")

    def stop(self):
        print("Tesla stopped")

    def fuel_type(self):
        print("Electric")


# Objects
car = Car()
bike = Bike()
tesla = Tesla()

# Call methods
car.start()
car.stop()
car.fuel_type()

print()

bike.start()
bike.stop()
bike.fuel_type()

print()

tesla.start()
tesla.stop()
tesla.fuel_type()