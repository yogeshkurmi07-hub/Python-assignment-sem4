#string reverse function
def reverse_string(s):
    return s[::-1]

#list sum function
def list_sum(lst):
    return sum(lst)

#main
text = input("Enter string: ")
numbers = [1, 2, 3, 4]

print("Reversed string:", reverse_string(text))
print("Sum of list:", list_sum(numbers))

'''
---Output---
Enter string: chandan
Reversed string: nadnahc
Sum of list: 10

'''