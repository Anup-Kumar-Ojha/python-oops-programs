# Create a Python program for a university student record system using encapsulation.
# Define a Student class with attributes name, roll_no, and a private variable __marks.
# Provide a setter method that assigns marks only if they are between 0 and 100, and a
# getter method to access them. Based on the marks, automatically calculate the grade
# (A, B, C, D, E, or F). Include a method show_details() to display the student’s name,
# roll number, marks, and grade. Create multiple student objects, set their marks using
# the setter method, and display their details.

class Student:
    def __init__(self,name,roll_no):
        self.name=name
        self.roll_no=roll_no
        self.__marks=0
    def set_mark(self,marks):
        if 0<=marks<=100:
            self.__marks=marks
    def get_mark(self):
        return self.__marks
    def show_details(self):
        print(f'Name: {self.name}\tRoll No.:{self.roll_no}\tMarks:{self.__marks}')
        if 91<=self.__marks<=100:
            print('Grade: A')
        elif 81<=self.__marks<=90:
            print('Grade: B')
        elif 71<=self.__marks<=80:
            print('Grade: C')
        elif 61<=self.__marks<=70:
            print('Grade: D')
        elif 51<=self.__marks<=60:
            print('Grade: E')
        elif 0<=self.__marks<=50:
            print('Grade: F')
s1=Student('cbsiu',32)
s1.set_mark(90)
s2=Student('nscoin',39)
s2.set_mark(92)
s1.show_details()
s2.show_details()