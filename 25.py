try:
    lst = [1, 2, 3]
    print(lst[5])  # index error

except IndexError:
    print("Index out of range")

except Exception as e:
    print("Other error:", e)

'''
---Output---
Index out of range

'''