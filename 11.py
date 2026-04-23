# Count frequency of each character

s = input("Enter a string: ")
freq = {}

for ch in s:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

print("Character frequencies:")
for key, value in freq.items():
    print(key, ":", value)

'''
---Output---
Enter a string: narendra modi
Character frequencies:
n : 2
a : 2
r : 2
e : 1
d : 2
  : 1
m : 1
o : 1
i : 1

'''