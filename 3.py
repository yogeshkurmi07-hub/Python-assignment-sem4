# Swapping using temporary variable
a = 5
b = 10

temp = a
a = b
b = temp

print("After swapping (temp):", a, b)

# Python way
x = 15
y = 20

x, y = y, x

print("After swapping (Python):", x, y)

'''
---Output---
After swapping (temp): 10 5
After swapping (Python): 20 15

'''