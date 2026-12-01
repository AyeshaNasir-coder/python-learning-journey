#conditional statement
# Type of conditional statement
print("if ---> Execute if the condition is True")
money = 10
if money ==10:
    print("We have lays packet")

print("if else--> Execute if True ,another if False")
money=5
if money==10:
    print("We have lays packet")
else:
    print("We  do not have lays packet")

print("if elif else--> check multiple condition in sequence")
money=int(input("pleasy give me money:"))
if money==100:
    print("I will have choco bar")
elif money==200:
    print("I will have  Cornetto")
else:
    print("I will have Magnum")

# Firstly if statement is check if if statemet is false then it moves to
# elif statement and if elif statement is also false then it moves to 
# else statement 

print("-----Practice Question------")

print("Check which number is greater?")
num1=int(input("Enter First number:"))
num2= int(input("Enter Second number:"))
if num1 > num2:
    print(f"{num1} is greater than {num2}")
else:
    print(f"{num2} is greater than {num1}")


print("check gender and print the greeting message")
gender=input("Enter your gender as char (M or F):")
if gender=="M" or gender =="m":
    print("Good Morning Sir")
else:
     print("Good Morning Madam")


print("Check the number is Even or Odd")
num=int(input("Enter number:"))
if num%2==0:
    print(f"{num} is even")
else:
     print(f"{num} is odd")


print("Eligible for vote or not")
name=input("Enter your name:")
age=int(input("Enter your age:"))
if age >= 18:
    print(f"Hello {name} you are a valid voter")
else:
     print(f"Hello {name} you are not  a valid voter")


print("Check for leap year")
year=int(input("Enter your year:"))
if year%100==0 and year%400==0:
    print("Its a leap year")
elif year%100!=0 and year%4==0: 
    print("Its a leap year")
else:
    print("Not a leap year")
    

print("elif ladder ")
temp=int(input("Enter temperature:"))
if temp < 0:
    print("Freezing Cold")
elif temp >= 0 and temp < 10:
      print("Very Cold")
elif temp >=10 and temp < 20:
      print("Cold")
elif temp >=20 and temp < 30:
      print("Pleasant")
elif temp >=30 and temp < 40:
      print("Hot")
else:
     print("Very hot")      