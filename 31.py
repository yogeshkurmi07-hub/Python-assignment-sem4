import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Create data using NumPy
data = np.array([10, 20, 30, 40, 50])

# Convert to DataFrame
df = pd.DataFrame(data, columns=["Values"])

print(df)

# Basic analysis
print("Mean:", df["Values"].mean())

# Plot
plt.plot(df["Values"])
plt.title("Data Analysis Plot")
plt.show()

'''
   Values
0      10
1      20
2      30
3      40
4      50
Mean: 30.0
'''