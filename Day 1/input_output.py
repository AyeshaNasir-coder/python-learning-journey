# Input and Output

# An f-string is used to insert variables or expressions directly inside a string.
# We write f before the quotation marks and use {} to insert variables.

name = "Ayesha"
age = 21
print(f"my name is {name} and age is {age}")


name = input("Enter your name:")
age = input("Enter your age:")
print(f"My name is {name} and my age is {age}")
print(type(age))

# practice question
# Question 1: Accept Numbers from a User and Print Them.
num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))
print(num1)
print(num2)


# Question 2:Take two numbers from the user and sum it
num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))
result=num1+num2
print(result)

# Question 3: Accept Age from the User and Print It.
age=int(input("Enter your age:"))
print("age:",age)


# Question 4: Accept Name, Age, Roll Number, and Course from the User and Display Them Using an F-string. Also Print the Data Type of Each Variable.
name=input("Enter your name:")
age=int(input("Enter  age:"))
roll_no= int(input("Enter roll_no:"))
course=input("Enter course:")
print(f"My name is {name} age is {age} enrolled in {course} and roll_no is {roll_no}")

print(type(name))
print(type(age))
print(type(roll_no))
print(type(course))