# operators

print("----Arithmetic Operators----")
# Arithmetic operator (addition(+),subtraction(-),multiplication(*),division(/),modulus(%),exponential(**),floor division(//))
a = 5
b = 4
print("a+b:",a+b)
print("a-b:",a-b)
print("a*b:",a*b)
print("a/b:",a/b)
print("a%b:",a%b)
print("a//b:",a//b)
print("a**b:",a**b)
# / --- Gives the division result.
# // ---Gives the floor of the division result.
# % ---Gives the remainder.

print("----Assignment Operators----")
# Assignment operators are used to assign a value to a variable
print("most basic assignment operator is =")

print("--Compound Assignment Operators--")
# Compound assignment operators combine an arithmetic operation with an assignment operator.(+=,-=,*=,/=,**=.//=)
a=12
a+=5
print("Addition:",a)

a-=5
print("Subtraction:",a)

a*=3
print("Multiplication:",a)

a/=4
print("Division:",a)

a**=4
print("Exponential:",a)

a//=6
print("Floor division:",a)

print("---Comparison Operators-----")
# Comparison operators are used to compare two values. They return a Boolean result: True or False (==, !=, >,<,>=,<=)
a=12
b=15
print("a==b:",a==b)
print("a!=b:",a!=b)
print("a<b:",a<b)
print("a>b:",a>b)
print("a<=b:",a<=b)
print("a>=b:",a>=b)

print("---String comparison by ASCII values---")
print(ord("A"))
print(ord("a"))
print("A"<"B")
print("ABC">"DEF")


print("---Logical Operators-----")
# logical operator  in python are used  to combine multiple condtions and combine a Boolean result (True or False).
#There are three types of logical operator 

# True-> Return True if both conditions are true 
print(34 < 56  and 63 == 63  and 25 > 10 )

# False -> Return False  if atleast one conditions is true 
print(34 < 56  or  63 != 63  or  25 > 10 )

# not-> Reverse the Boolean value
print( not (34 < 56  or  63 != 63 ))
print( not (34 < 56  and  63 != 63 ))

print("----- practice Question-------")
print(126 > 130)   # False

print((456 == 456) != (235 == 236))   # True

print(12 < 10 or 45 == 56 or 69 > 70 or 15 != 13)  # True

print(True and bool(0))  # False

