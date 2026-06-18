# Write a Python program using two classes, Person and College, to demonstrate object
# composition. The College class should create two Person objects inside its
# constructor, one with gender "female" and the other with "male". Create a College
# object and print the gender of both students.

class Person:
    def __init__(self,gender):
        self.gender=gender
class College:
    def __init__(self):
        self.student1 = Person("female")
        self.student2 = Person("male")
        
college = College()
print("Student 1 Gender:", college.student1.gender)
print("Student 2 Gender:", college.student2.gender)
