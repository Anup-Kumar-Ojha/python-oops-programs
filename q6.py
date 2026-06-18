# Write a Python program to demonstrate the role of the __new__ method in object
# creation, especially when working with immutable objects. Create a class that
# overrides __new__ to print a message, create the instance manually using
# object.__new__(), and then use __init__ to print another message during
# initialization. Also show how __new__ can be used to modify the value of an
# immutable object (such as an integer) at creation time. Create objects and observe how
# __new__ executes before __init__ and how it controls the creation of immutable
# types.

class Demo:
    def __new__(cls):
        print('__new__ object called')
        obj=object.__new__(cls)
        return obj
    def __init__(self):
        print('__init__ method called')
print('Demo object created')
d=Demo()