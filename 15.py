# List Functions
lst = [4, 1, 9, 2]

print("List:", lst)

print("Length:", len(lst))   # number of elements
print("Max:", max(lst))     # largest element
print("Min:", min(lst))      # smallest element
print("Sum:", sum(lst))      # sum of elements

print("Sorted:", sorted(lst))    # returns new sorted list
print("Original list:", lst)     # original unchanged

# List methods
lst.append(10)                  # add element
lst.insert(1, 5)                # insert at index
lst.remove(9)                   # remove element
lst.reverse()                   # reverse list

print("Updated list:", lst)


# String Functions
s = "python programming"

print("\nString:", s)

print("Length:", len(s))
print("Upper:", s.upper())
print("Lower:", s.lower())
print("Title:", s.title())

print("Count of 'p':", s.count('p'))
print("Find 'gram':", s.find("gram"))   # returns index

print("Replace:", s.replace("python", "java"))

print("Split:", s.split())      # converts string → list
print("Is Alphabetic:", s.isalpha())
print("Is Numeric:", s.isnumeric())


# Dictionary Functions
d = {"a": 1, "b": 2, "c": 3}

print("\nDictionary:", d)

print("Length:", len(d))
print("Keys:", d.keys())
print("Values:", d.values())
print("Items:", d.items())

# Accessing
print("Get value of 'a':", d.get("a"))

# Updating
d.update({"d": 4})

# Removing elements
removed = d.pop("b")    # removes key 'b'
print("Removed value:", removed)

print("Updated dictionary:", d)

'''
---Output---
List: [4, 1, 9, 2]
Length: 4
Max: 9
Min: 1
Sum: 16
Sorted: [1, 2, 4, 9]
Original list: [4, 1, 9, 2]
Updated list: [10, 2, 1, 5, 4]

String: python programming
Length: 18
Upper: PYTHON PROGRAMMING
Lower: python programming
Title: Python Programming
Count of 'p': 2
Find 'gram': 10
Replace: java programming
Split: ['python', 'programming']
Is Alphabetic: False
Is Numeric: False

Dictionary: {'a': 1, 'b': 2, 'c': 3}
Length: 3
Keys: dict_keys(['a', 'b', 'c'])
Values: dict_values([1, 2, 3])
Items: dict_items([('a', 1), ('b', 2), ('c', 3)])
Get value of 'a': 1
Removed value: 2
Updated dictionary: {'a': 1, 'c': 3, 'd': 4}

'''