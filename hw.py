# 1. Student Dictionary

student = {
    "Name": "Rahul",
    "Age": 20,
    "Branch": "Computer Engineering"
}

print("Student Details:", student)
print("Student Age:", student["Age"])


# 2. Products Dictionary

products = {
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 1000
}

print("Mouse Price:", products["Mouse"])

products["Keyboard"] = 1200

print("Updated Products:", products)


# 3. Calculate Grade

def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "F"

marks = int(input("Enter marks: "))
print("Grade:", calculate_grade(marks))


# 4. Reverse Number

def reverse_number(num):
    rev = 0

    while num > 0:
        digit = num % 10
        rev = rev * 10 + digit
        num = num // 10

    return rev

num = int(input("Enter number: "))
print("Reverse Number:", reverse_number(num))