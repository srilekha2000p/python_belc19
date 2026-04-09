from abc import ABC, abstractmethod

"""
1. Abstract class contains abstract and normal methods
2. No object can be created out of Abstract class
3. Child classes inheriting an abstract class must override the abstract methods
"""

class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass

class Dog(Animal):
    def make_sound(self):
        print("Woof")

class Cat(Animal):
    def make_sound(self):
        print("Meow")

dog1=Dog()
cat1=Cat()

dog1.make_sound()
cat1.make_sound()