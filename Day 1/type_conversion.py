# type conversion 

# There are two types of conversion 
# 1.explicit
# 2.implicit

#Explicit type conversion means manually changing one data type into another data type using built-in functions.

#Examples:
# int(), float(), str(), bool(), complex()

print("---- string to int-----")
a="123"
b=int(a)
print(b)   # 123
print(type(b))   # <class 'int'>

print("------int to float-----")
c=10
d=float(c)
print(d)    #10.0
print(type(d))   # <class 'float'>

print("------int to string-------")
e=12
f=str(e)
print(f)      # 12
print(type(f))    # <class 'str'>

# Invalid Type Conversion: When we convert a str containing text (e.g., "Ayesha") into int using int("Ayesha")or float using float("Ayesha"), Python raises a ValueError.
#x="Ayesha"
#y=int(x)
#print(y)
#print(type(y))
#ValueError: invalid literal for int() with base 10: 'Ayesha'

print("------boolean-------")
# Boolean conversion means converting any data type into True or False using the bool() function.
g=0
print(bool(g))   # False
h=1
print(bool(h))   # True
# Imp point:
# there are seven falsy  values e.g: False,0,0.0,"",().{},[]
print(bool(0))      #False
print(bool(0.0))    #False
print(bool(False))   #False
print(bool(""))      #False
print(bool(()))      #False
print(bool({}))      #False
print(bool([]))      #False

print("--------int to complex--------")
x=10
y=complex(x)
print(y)     # (10+0j)
print(type(y))   #   <class 'complex'>


print("------float to complex---------")
p=5.5
q=complex(p)
print(q)      #   (5.5+0j)
print(type(q))   #  <class 'complex'>


# Implicit 
#Implicit means Python automatically converts one data type into another.
a=12
b=4
c=a/b
print(c)   #  3.0
print(type(c))   # <class 'float'>


a = 10
b = 2.5
c = a + b
print(c)    # 12.5
print(type(c))  # <class 'float'>

