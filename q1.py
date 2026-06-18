# Write a Python program using a Student class that stores a student’s name and roll
# number. The program should allow the user to enter how many students they want to
# add, take the details (name and roll) for each student through keyboard input, create a
# Student object for every entry, store all objects inside a list, and finally display the
# details of all students using a loop.

class student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
n=int(input('Enter number of students'))
i=n
student_detail=[]
while i>0:
    name=input('Enter name of student')
    roll=int(input('Enter roll of student'))
    s=student(name,roll)
    student_detail.append(s)
    i-=1
for student in student_detail:
    print(f"{student.name}:{student.roll}")