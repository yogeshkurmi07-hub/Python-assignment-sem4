try:
    a = int(input("Enter number: "))
    b = int(input("Enter another number: "))

    print("Division:", a / b)

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Invalid input")

'''
---Output---
Enter number: 44
Enter another number: 27
Division: 1.6296296296296295


'''