import pandas as pd

df = pd.read_csv("28.csv")

print("First 5 rows:")
print(df.head())

print("\nSummary:")
print(df.describe())

'''
---Output---
First 5 rows:
   id   name  age department  salary
0   1   Amit   18      Sales   25000
1   2   Riya   20         HR   30000
2   3   John   22         IT   40000
3   4  Sneha   19      Sales   27000
4   5  Arjun   23         IT   45000

Summary:
             id        age        salary
count  10.00000  10.000000     10.000000
mean    5.50000  20.200000  33800.000000
std     3.02765   2.299758   9330.952077
min     1.00000  17.000000  22000.000000
25%     3.25000  18.250000  26250.000000
50%     5.50000  20.000000  32500.000000
75%     7.75000  21.750000  39500.000000
max    10.00000  24.000000  50000.000000

'''