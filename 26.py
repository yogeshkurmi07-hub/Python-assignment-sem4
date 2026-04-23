class NegativeNumberError(Exception):
    pass


try:
    num = int(input("Enter a number: "))

    if num < 0:
        raise NegativeNumberError("Negative number not allowed")

    print("Valid number")

except NegativeNumberError as e:
    print(e)

finally:
    print("Execution completed")

'''
---Output---
Enter a number: 23
Valid number
Execution completed


'''