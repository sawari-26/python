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
    

class Bank:
    def __init__(self, acc_no, balc):
        self.acc_no = acc_no
        self.balc = balc

    def deposite(self,amt):
        self.balc = self.balc = amt



class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def display(self):
        print("Dog Name:", self.name)
        print("Dog Breed:", self.breed)
        

d1 = Dog("Tommy", "Labrador")
d2 = Dog("Rocky", "German Shepherd")
d3 = Dog("Bruno", "Pug")
d4 = Dog("Max", "Bulldog")
d5 = Dog("Jack", "Golden Retriever")

d1.display()
d2.display()
d3.display()
d4.display()
d5.display()       


class Car:
    def __init__(self, name, brand, color, year):
        self.name = name
        self.brand = brand
        self.color = color
        self.year = year

    def display(self):
        print("Car Name:", self.name)
        print("Brand:", self.brand)
        print("Color:", self.color)
        print("Year:", self.year)

        if self.year < 2000:
            print(self.name, "should go in scrap.")

c1 = Car("Swift", "Maruti", "Red", 2015)
c2 = Car("Nano", "Tata", "White", 1998)

print("c1")
print("c2")
'''
class calculator:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2
    
    def add(self):
        return self.num1 + self.num2
    def subtract(self):         
        return self.num1 - self.num2
    def multiply(self):
        return self.num1 * self.num2
    def divide(self):
        if self.num2 != 0:
            return self.num1 / self.num2
        else:
            return "Error: Division by zero"

object =calculator(10  , 5)
print(object.add())
print(object.subtract())
print(object.multiply())
print(object.divide())