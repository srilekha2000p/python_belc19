class Parent():
    def __init__(self,a: int,b: int):
        self.a = a
        self.b = b
    def add_two_numbers(self):
        return self.a + self.b

class Parent1():
    def __init__(self):
        print("Parent 1")

"""
Child class inherits all the properties of parent class while having it's own properties. Multiple inheritance is allowed. super keyword is just an alias to the parent class name. We can use Parent() instead of super() while inheriting the properties in a child class
"""

class Child(Parent):
    def __init__(self, a: int, b: int, c: int):
        super().__init__(a,b)
        self.c = c
    def add_three_numbers(self):
        return self.add_two_numbers() + self.c
    #Function overriding. Child function takes priority over parent function when they have same name and called from child class object
    def add_two_numbers(self):
        return (self.a + self.b)*2

class Child1(Parent,Parent1):
    def __init__(self, a, b):
        Parent().__init__(a,b)
        Parent1().__init___(self)

prnt = Parent(2,3)
chld = Child(3,4,3)

print(prnt.add_two_numbers())
print(chld.add_two_numbers())
print(chld.add_three_numbers())