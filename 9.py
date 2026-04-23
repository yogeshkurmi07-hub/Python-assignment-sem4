for i in range(1, 11):

    if i == 5:
        continue  # skip 5

    if i == 8:
        break  # stop loop

    if i == 3:
        pass  # does nothing

    print(i)

'''
---Output---
1
2
3
4
6
7

'''