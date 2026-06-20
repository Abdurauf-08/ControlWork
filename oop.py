# 1) Инкапсуляция
import math


class Person:
    def __init__(self, age):
        self.__age = age

    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age < 0 :
            return False
        self.__age = age
        return True
p = Person(20)
p.set_age(25)
print(p.get_age())
if not p.set_age(-5):
    print("Ошибка: возраст не может быть отрицательным")




# 2) Наследование
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "I am an animal"


class Dog(Animal):
    def speak(self):
        return "Woof"


class Cat(Animal):
    def speak(self):
        return "Meow"

dog = Dog("Buddy")
cat = Cat("Kitty")
print(dog.name ,dog.speak())
print(cat.name ,cat.speak())


# 3) Полиморфизм
class Vehicle:
    def move(self):
        return "Vehicle is moving"

class Car (Vehicle):
    def move(self):
        return "Car is driving"


class Bicycle(Vehicle):
    def move(self):
        return "Bicycle is pedalling"


class Airplane(Vehicle):
    def move(self):
        return "Airplane is flying"

car = Car()
bicycle = Bicycle()
print(car.move())
print(bicycle.move())


# 4) Абстракция
from abc import ABC, abstractmethod
class Shape (ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__ (self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height



class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * (self.radius ** 2)
rect = Rectangle(10, 5)
circle = Circle(7)
print(rect.area())
print(circle.area())





