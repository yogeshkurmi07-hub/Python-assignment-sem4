# Taking user input
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Exponent:", num1 ** num2)


if num2 != 0:
    print("Division:", num1 / num2)
    print("Modulus:", num1 % num2)
else:
    print("Division not possible (division by zero)")


'''
---Output---
Enter first number: 9
Enter second number: 0
Addition: 9.0
Subtraction: 9.0
Multiplication: 0.0
Exponent: 1.0
Division not possible (division by zero)

'''
