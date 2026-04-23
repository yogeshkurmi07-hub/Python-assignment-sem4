import pandas as pd

df = pd.read_csv("29.csv")

# Filtering
filtered = df[df["age"] > 18]
print("Filtered data:\n", filtered)

# Grouping
grouped = df.groupby("age").size()
print("\nGrouped data:\n", grouped)

'''
---Output---
Filtered data:
    id    name  age department  salary
1   2    Riya   20         HR   30000
2   3    John   22         IT   40000
3   4   Sneha   19      Sales   27000
4   5   Arjun   23         IT   45000
6   7   Rahul   21      Sales   35000
7   8    Neha   20         IT   38000
9  10  Simran   24      Sales   50000

Grouped data:
 age
17    1
18    2
19    1
20    2
21    1
22    1
23    1
24    1
dtype: int64

'''