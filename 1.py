#Int and float type conversion

a = 10   #integer
b = 5.5  #float

print("Int value:", a, "Type:", type(a))
print("Float value:", b, "Type:", type(b))

#Type conversion
c = float(a)    # int → float
d = int(b)      # float → int

print("float value:", c)
print("int value:", d)

'''
---Output---
Integer value: 10 Type: <class 'int'>
Float value: 5.5 Type: <class 'float'>
Converted int to float: 10.0
Converted float to int: 5

'''
