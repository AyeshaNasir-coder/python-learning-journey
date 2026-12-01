#  How string work
# string take more space than other data types like int, float
# String stores every character with their Unicode
print("-----check character to unicode---------")
a="A"
print(ord(a))     #ord  is used toh check unicode of character
b="B"
print(ord(b))


print("--------check unicode to character-------")
a=65
print(chr(a))
b=66
print(chr(b))   # chr is used to check character of unicode

print("------string indexing-------")
# positive indexing start from 0 (left to right)
name="Ayesha"
print(name[0])
print(name[1])
print(name[2])
print(name[3])
print(name[4])
print(name[5])
print("-------------------")
#  negative indexing start from -1 (right to left)
Father_name="Nasir"
print(Father_name[-1])
print(Father_name[-2])
print(Father_name[-3])
print(Father_name[-4])
print(Father_name[-5])

print("------string slicing-------")
# string[start : stop : step]
# Start: The index where slicing starts.
# Stop: The index where slicing stops (stop index is not included).
# Step: The number of characters to skip.
a="Ayesha Nasir"
print(a[0:6:1])
print(a[7:12:1])
print(a[:9:2])
print(a[::])
print(a[-1:-10:-2])

