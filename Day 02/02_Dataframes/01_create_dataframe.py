'''A DataFrame is a two-dimensional (2D) labelled data structure in Pandas that stores data in
#rows and columns.'''

import pandas as pd

In simple words, a DataFrame is like an Excel spreadsheet or database table.
data = [
    [101, "Husen", 85],
    [102, "Rahul", 90],
    [103, "Aman", 95]
]

df = pd.DataFrame(data)

print(df)

# Accessing DataFrame columns
print(df[0])
print(df[1])
print(df[2])
