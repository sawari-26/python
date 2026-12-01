'''
class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

def getAge(self):
    return self.age

p1 = Person("sawari", 20)

p_name = p1.name
print("Name:", p_name)
print("Age:", p1.age)

import math
class Circle:

    
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius


r = float(input("Enter radius: "))

c1 = Circle(r)

print("Radius:", c1.radius)
print("Area of Circle:", c1.area())
'''
'''
class Course_info:
    collegeName = "Saraswati College"

    def __init__(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration

    def showInfo(self):
        print(
            f"My course is {self.course_name} "
            f"of duration {self.duration} at {self.collegeName}"
        )


course_name = input("Enter course name: ")
duration = input("Enter duration: ")

c = Course_info(course_name, duration)
c.showInfo()

class Course_info:
    collegeName = "Saraswati"

    def __init__(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration

    def showInfo(self):
        print(
            f"My course is {self.course_name} "
            f"of duration {self.duration} at {self.collegeName}"
        )


c = Course_info("cse-aiml", "4 years")
c.showInfo()

class Course:
    def __init__(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration

    def course_details(self):
        return f"Course: {self.course_name}, Duration: {self.duration} years"
    
my_course = Course("IT", 4)
my_course2 = Course("BE", 5)

print(my_course.course_name)
print(my_course.duration)

print(my_course.course_details())
print(my_course2.course_details())


class Course:
    def __init__(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration

    def course_details(self):
        return f"Course: {self.course_name}, Duration: {self.duration} years"


my_course = Course("IT", 4)
my_course2 = Course("BE", 5)
my_course3 = Course("CSE-AIML", 4)
my_course4 = Course("BSc Data Science", 3)

courses = [my_course, my_course2, my_course3, my_course4]

for c in courses:
    print(c.course_details())
    '''

class Bank:
    def __init__(self, acc_no, balc):
        self.acc_no = acc_no
        self.balc = balc

    def deposite(self,amt):
        self.balc = self.balc = amt
       