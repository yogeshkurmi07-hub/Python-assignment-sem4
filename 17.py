
file = open("sampleText.txt", "r")

print("Using read():")
print(file.read())

file.seek(0)  # reset pointer

print("\nUsing readline():")
print(file.readline())

file.seek(0)

print("\nUsing readlines():")
print(file.readlines())

file.close()

'''
---Output---
Using read():
This is a python mid 2 assignment
and i am making this with the help of chatGPT :)

Using readline():
This is a python mid 2 assignment


Using readlines():
['This is a python mid 2 assignment\n', 'and i am making this with the help of chatGPT :)']

'''