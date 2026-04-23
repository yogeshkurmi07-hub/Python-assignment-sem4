file = open("20.txt", "r")

print(file.read(5))   # read first 5 chars

file.seek(0)          # go back to beginning
print(file.read(5))

file.seek(10)         # jump to position 10
print(file.read(5))

file.close()

'''
---Output---
Hi.. 
Hi.. 
h Kur

'''