# List creation
n = [10, 20, 30, 40, 50]

# Slicing
print("First 3 elements:", n[:3])
print("Last 2 elements:", n[-2:])

# Manipulation
n.append(60)      # add element
n.remove(20)      # remove element
n.insert(1, 15)   # insert at index

print("Updated list:", n)

'''
---Output---
First 3 elements: [10, 20, 30]
Last 2 elements: [40, 50]
Updated list: [10, 15, 30, 40, 50, 60]

'''